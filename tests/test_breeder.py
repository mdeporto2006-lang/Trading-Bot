import json
import random
from datetime import date

from tradebot.breeder import genome as gm
from tradebot.breeder.data import Session, shuffled, split_days, synthetic
from tradebot.breeder.evolve import Breeder, BreedOptions, fitness, passes
from tradebot.breeder.report import build, html, markdown
from tradebot.breeder.sim import metrics, simulate_session


def _session(bars, atr=10.0, trend=1.0):
    t = [570 + 5 * i for i in range(len(bars))]
    o, h, l, c = (list(x) for x in zip(*bars))
    return Session("ES=F", date(2026, 11, 2), 5, t, o, h, l, c, [100.0] * len(bars), 570, 960,
                   prev_close=o[0], atr=atr, trend={5: trend, 10: trend, 20: trend, 60: trend})


def _genes(**kw):
    g = gm.textbook("intraday_mom", random.Random(1))
    g.update(symbols=["ES=F"], mom_window_min=15, mom_threshold_atr=0.0, mom_from="open", stop_mode="atr",
             stop_atr=0.5, target_r=1.0, entry_start_min=0, entry_end_min=30)
    g.update(kw)
    return g


def test_mutation_and_crossover_stay_in_the_space():
    rng = random.Random(3)
    a, b = gm.random_genome(rng, "orb"), gm.random_genome(rng, "vwap_revert")
    for _ in range(200):
        c, notes = gm.mutate(gm.crossover(a, b, rng), rng)
        assert notes and c["symbols"]
        for k, g in gm.SPACE.items():
            if g.kind == "choice":
                assert c[k] in g.values
            else:
                assert g.lo <= c[k] <= g.hi
        a = c


def test_signal_acts_on_next_bar_and_stop_wins_ties():
    # 3 bars up (signal on bar 2 close), bar 3 opens 100.5, then a bar that hits both stop and target.
    bars = [(100, 100.5, 99.9, 100.2), (100.2, 100.6, 100.1, 100.4), (100.4, 100.8, 100.3, 100.5),
            (100.5, 100.6, 100.4, 100.5), (100.5, 120, 80, 100)] + [(100, 100.1, 99.9, 100)] * 70
    tr = simulate_session(_genes(), _session(bars))
    assert len(tr) == 1
    t = tr[0]
    assert t.entry_t == 585 and t.entry == 100.5 + 0.25  # next bar open + 1 tick slippage
    assert t.reason == "stop" and t.pnl < 0  # both hit in one bar: the stop counts


def test_target_needs_a_trade_through():
    bars = [(100, 100.5, 99.9, 100.2), (100.2, 100.6, 100.1, 100.4), (100.4, 100.8, 100.3, 100.5),
            (100.5, 100.6, 100.4, 100.5)]
    # target = 100.75 + 5 = 105.75: touching exactly doesn't fill, one tick through does
    touch = bars + [(100.5, 105.75, 100.4, 101)] + [(101, 101.1, 100.9, 101)] * 70
    through = bars + [(100.5, 106.0, 100.4, 101)] + [(101, 101.1, 100.9, 101)] * 70
    assert simulate_session(_genes(), _session(touch))[0].reason != "target"
    assert simulate_session(_genes(), _session(through))[0].reason == "target"


def test_gates_reject_high_win_rate_that_loses_money():
    fake = {"trades": 100, "wins": 90, "win_rate": 0.9, "exp_r": -0.05, "pf": 0.8}
    real = {"trades": 100, "wins": 55, "win_rate": 0.55, "exp_r": 0.2, "pf": 1.5}
    assert not passes(fake, 30, True) and passes(real, 30, True)
    assert fitness(real, 30, True) > fitness(fake, 30, True)
    thin = {"trades": 100, "wins": 70, "win_rate": 0.7, "exp_r": 0.01, "pf": 1.02}
    assert not passes(thin, 30, strict=True) and passes(thin, 30)


def test_shuffle_keeps_days_and_sizes():
    data = synthetic(["ES=F"], days=5)
    sh = shuffled(data)
    a, b = data["ES=F"][0], sh["ES=F"][0]
    assert a.day == b.day and len(a) == len(b) and a.c != b.c


def test_end_to_end_breed_and_report_keeps_holdout_out_of_breeding():
    data = synthetic(["ES=F", "CL=F"], days=24)
    br = Breeder(data, BreedOptions(population=16, generations=3, min_trades=5, finalists=5))
    br.evolve()
    sel = br.select()
    train, val, hold = split_days(data)
    assert not set(train) & set(hold) and max(train) < min(val) <= max(val) < min(hold)
    champ = br.bots[sel["champion"]]
    assert "holdout" in champ and sel["lineage"][0] == champ["id"]
    for bid in sel["lineage"]:
        for p in br.bots[bid]["parents"]:
            assert br.bots[p]["gen"] < br.bots[bid]["gen"]
    rep = build(br, sel, [], None, {"source": "synthetic", "interval": 5, "symbols": list(data), "sessions": 24,
                                     "first_day": "x", "last_day": "y", "warnings": []})
    json.dumps(rep, default=str)
    assert "Holdout" in markdown(rep)
    page = html(rep)
    assert "/*BREEDER_DATA*/null" not in page and sel["champion"] in page


def test_10k_account_sizes_in_whole_contracts_and_skips_oversized_stops():
    bars = [(100, 100.5, 99.9, 100.2), (100.2, 100.6, 100.1, 100.4), (100.4, 100.8, 100.3, 100.5),
            (100.5, 100.6, 100.4, 100.5), (100.5, 120, 80, 100)] + [(100, 100.1, 99.9, 100)] * 70
    one = simulate_session(_genes(), _session(bars))[0]
    # stop 5 points on MES = $25 + $1.50 commission + $1.25 slippage = $27.75 a contract: 3 fit in $100
    sized = simulate_session(_genes(), _session(bars), risk_usd=100)[0]
    assert one.qty == 1 and sized.qty == 3
    assert abs(sized.pnl - 3 * one.pnl) < 1e-9 and abs(sized.r - sized.pnl / 100) < 1e-9
    assert -100 <= sized.pnl < 0  # a normal stop-out stays inside the $100 budget
    skips = {}
    wide = simulate_session(_genes(stop_atr=1.0), _session(bars, atr=50.0), risk_usd=100, skips=skips)
    assert wide == [] and skips == {"ES=F": 1}  # 50-point stop = $250 for one contract: skipped


def test_10k_report_shows_balances():
    data = synthetic(["ES=F", "CL=F"], days=24)
    br = Breeder(data, BreedOptions(population=16, generations=3, min_trades=5, finalists=5, risk_usd=100,
                                    account=10000))
    br.evolve()
    sel = br.select()
    assert "champion_skipped" in sel
    meta = {"source": "synthetic", "interval": 5, "symbols": list(data), "sessions": 24, "first_day": "x",
            "last_day": "y", "warnings": [], "account": {"start": 10000, "risk": 100, "max_qty": 20}}
    rep = build(br, sel, [], None, meta)
    assert "skipped" in rep["champion"] and all("qty" in t for t in rep["champion"]["trades"]["holdout"])
    md = markdown(rep)
    assert "$10,000 account" in md and "Balance from $10,000" in md
    page = html(rep)
    assert "Bot Breeder Lab $10K" in page and "/*BREEDER_DATA*/null" not in page


def test_hall_of_fame_keeps_champions_and_retests_on_new_days(tmp_path):
    from tradebot.breeder import hall
    data = synthetic(["ES=F", "CL=F"], days=24)
    br = Breeder(data, BreedOptions(population=16, generations=2, min_trades=5, finalists=5))
    br.evolve()
    sel = br.select()
    meta = {"source": "synthetic", "interval": 5, "symbols": list(data), "sessions": 24, "first_day": "x",
            "last_day": max(br.hold).isoformat(), "warnings": []}
    rep = build(br, sel, [], None, meta)
    old = hall.entry_from_report(rep) | {"key": "old", "id": "G9-1", "data_to": min(br.hold).isoformat()}
    path = tmp_path / "hall.json"
    hall.save(path, [old])
    entries = hall.retest(hall.add(hall.load(path), hall.entry_from_report(rep)), br)
    assert [e["id"] for e in entries] == ["G9-1", sel["champion"]]
    assert entries[0]["now"]["since_days"] == len(br.hold) - 1 and entries[1]["now"]["since_days"] == 0
    assert entries[1]["now"]["holdout"] == rep["champion"]["holdout"]  # same genes, same days, same result
    hall.save(path, entries)
    again = hall.add(hall.load(path), hall.entry_from_report(rep))
    assert len(again) == 2 and again[1]["times_crowned"] == 2 and "now" not in again[0]
    rep["hall_of_fame"] = entries
    assert "Hall of fame" in markdown(rep)


def test_checkpoint_continues_breeding_and_keeps_holdout_after_ancestors(tmp_path):
    from tradebot.breeder import checkpoint
    data = synthetic(["ES=F", "CL=F"], days=24)
    opts = BreedOptions(population=16, generations=3, min_trades=5, finalists=5)
    first = Breeder(data, opts)
    first.evolve()
    path = tmp_path / "ck.json"
    ck = checkpoint.save(path, None, [(1, first)], "run1", 3)
    assert ck["generations_total"] == 3 and [e["id"] for e in ck["population"]] == first.final_pop
    ck = checkpoint.load(path)
    # pretend the ancestors trained one day into this run's holdout: that day must be dropped
    hold = sorted(first.hold)
    nxt = Breeder(data, opts, start=checkpoint.starts(ck, 0), gen_offset=ck["generations_total"],
                  bred_through=hold[0].isoformat(), next_n=ck["next_n"])
    assert min(nxt.hold) > hold[0] and len(nxt.hold) == len(hold) - 1
    nxt.evolve()
    carried = [b for b in nxt.bots.values() if b["how"] == "checkpoint"]
    # carried bots keep their ids (the tree links across runs); new bots never reuse an old id
    assert carried and {b["id"] for b in carried} <= set(first.final_pop)
    new_ids = {b for b, x in nxt.bots.items() if x["how"] != "checkpoint"}
    assert new_ids and not new_ids & set(first.bots) and all(b.startswith("G3-") or b.startswith("G4-")
                                                              or b.startswith("G5-") or b.startswith("G6-") for b in new_ids)
    ck2 = checkpoint.save(path, ck, [(1, nxt)], "run2", 3)
    assert ck2["generations_total"] == 6 and [h["from_gen"] for h in ck2["history"]] == [0, 3]


def test_rr_rule_raises_targets_and_skips_close_vwap_targets():
    bars = [(100, 100.5, 99.9, 100.2), (100.2, 100.6, 100.1, 100.4), (100.4, 100.8, 100.3, 100.5),
            (100.5, 100.6, 100.4, 100.5), (100.5, 100.6, 100.4, 100.5)] + [(100.5, 100.6, 100.4, 100.5)] * 70
    t = simulate_session(_genes(target_r=0.5), _session(bars), min_rr=3.0)[0]
    risk = t.entry - t.stop
    assert abs((t.target - t.entry) - 3.0 * risk) < 0.25  # 0.5R target raised to 3R (tick rounding)
    br = Breeder(synthetic(["ES=F"], days=12), BreedOptions(population=8, generations=1, min_trades=2, min_rr=3.0))
    br.evolve()
    assert all(b["genes"]["target_r"] >= 3.0 for b in br.bots.values())


def test_win_bar_ranks_bots_that_meet_it_first():
    hi = {"trades": 50, "wins": 31, "win_rate": 0.62, "exp_r": 0.1, "pf": 1.3}
    lo = {"trades": 50, "wins": 25, "win_rate": 0.50, "exp_r": 0.9, "pf": 3.0}
    assert fitness(hi, 30, True, 0.6) > fitness(lo, 30, True, 0.6)
    assert fitness(hi, 30, True) < fitness(lo, 30, True)  # without the bar, expectancy can win


def test_tree_archive_grows_across_runs_and_links_carried_bots(tmp_path):
    from tradebot.breeder import checkpoint, tree
    data = synthetic(["ES=F", "CL=F"], days=24)
    opts = BreedOptions(population=12, generations=3, min_trades=5, finalists=4)
    arch, ck, prev = tree.load(tmp_path / "t.json"), None, None
    for run in range(3):
        br = Breeder(data, opts, start=checkpoint.starts(ck, 0), gen_offset=(ck or {}).get("generations_total", 0),
                     next_n=(ck or {}).get("next_n", 0))
        br.evolve()
        sel = br.select()
        arch = tree.merge(arch, br, [sel["champion"]], f"run{run}", recent=100, recent_dead=100)
        ck = checkpoint.save(tmp_path / "ck.json", ck, [(1, br)], f"run{run}", 3, br)
        if prev:  # every carried-over bot is the same node as in the last run
            assert all(b in prev for b, x in br.bots.items() if x["how"] == "checkpoint")
        prev = set(br.final_pop)
    assert [g["gen"] for g in arch["gens"]] == list(range(10))  # 0..9: one continuous generation axis
    assert max(b["a"] for b in arch["bots"].values()) == 9
    tree.save(tmp_path / "t.json", arch)
    assert tree.load(tmp_path / "t.json")["runs"][-1]["to_gen"] == 9
