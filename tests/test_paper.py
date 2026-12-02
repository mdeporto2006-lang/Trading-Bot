import argparse
import csv
import json
import random

from tradebot.breeder import genome as gm
from tradebot.paper import commands as pc


def _entry(i, genes, holdout, crowned="2026-12-02T19:00:00+00:00"):
    return {"key": gm.key(genes), "id": f"G{i}", "family": genes["family"], "about": gm.describe(genes),
            "genes": genes, "crowned": crowned, "data_from": "2026-09-23", "data_to": "2026-12-02",
            "times_crowned": 1, "at_crowning": {"holdout": holdout}}


def _hold(trades, wins, total_r):
    return {"trades": trades, "wins": wins, "win_rate": wins / trades, "exp_r": total_r / trades,
            "total_r": total_r, "total_usd": total_r * 100}


def _hall(tmp_path):
    rng = random.Random(7)
    g = [gm.random_genome(rng, f) for f in ("intraday_mom", "orb", "trend_pullback", "intraday_mom", "orb")]
    g[0].update(symbols=["ES=F", "RTY=F"], target_r=0.5)
    g[3].update(family="intraday_mom", symbols=["NQ=F"])
    g[1]["symbols"] = ["CL=F"]
    g[2]["symbols"] = ["YM=F"]
    g[4]["symbols"] = ["GC=F"]
    hall = [_entry(1, g[0], _hold(10, 7, 1.9)),
            _entry(2, g[1], _hold(19, 6, 1.1)),
            _entry(3, g[2], _hold(20, 5, -0.5)),                                  # lost on its holdout: never picked
            _entry(4, g[3], _hold(10, 7, 1.9), crowned="2026-12-02T18:00:00+00:00"),  # same holdout trades as G1
            _entry(5, g[4], _hold(9, 7, 1.0))]
    p = tmp_path / "hall.json"
    p.write_text(json.dumps({"champions": hall}))
    return p


def _export(tmp_path, hof, run="docs/breeder-10k/latest.json", top=3, **kw):
    args = argparse.Namespace(hof=str(hof), run=run, top=top, allow_similar=False, risk=None, min_rr=None,
                              bot_loss=300, all_loss=600, max_open=6, max_trades=40, dir=str(tmp_path))
    for k, v in kw.items():
        setattr(args, k, v)
    pc.export(args, tmp_path)
    return (tmp_path / "bots.txt").read_text()


def test_export_picks_profitable_distinct_champions_with_the_risk_rules(tmp_path):
    txt = _export(tmp_path, _hall(tmp_path))
    ids = [l.split("=", 1)[1] for l in txt.splitlines() if l.startswith("id=")]
    assert ids == ["G1", "G2", "G5"]  # G3 lost on its holdout, G4 repeats G1's trades
    assert "risk_usd=100.0" in txt and "min_rr=3.0" in txt
    assert "(target raised to 3R by the reward:risk rule)" in txt  # G1 has a 0.5R target
    assert "nt_root=MES" in txt and "nt_root=M2K" in txt and "multiplier=5.0" in txt and "open_min=570" in txt
    for k in gm.SPACE:
        assert f"gene.{k}=" in txt
    meta = json.loads((tmp_path / "bots.json").read_text())
    assert meta["risk"]["risk_usd"] == 100 and meta["risk"]["bot_daily_loss_usd"] == 300


def test_export_risk_can_be_overridden(tmp_path):
    txt = _export(tmp_path, _hall(tmp_path), top=1, risk=50, min_rr=2)
    assert "risk_usd=50.0" in txt and "min_rr=2.0" in txt and txt.count("[bot ") == 1


def test_export_falls_back_to_the_runs_champion(tmp_path):
    txt = _export(tmp_path, tmp_path / "missing.json")
    assert txt.count("[bot ") <= 1
    run = json.loads(open("docs/breeder-10k/latest.json").read())
    if (run["champion"].get("holdout") or {}).get("exp_r", 0) > 0:
        assert f"id={run['champion']['id']}" in txt


def test_compare_flags_a_bot_far_below_its_backtest(tmp_path):
    _export(tmp_path, _hall(tmp_path), top=1)
    b1 = json.loads((tmp_path / "bots.json").read_text())["bots"]["B1"]
    cols = ("logged_utc,account,bot,bot_id,bot_key,status,symbol,instrument,day,dir,entry_time,exit_time,entry,exit,"
            "stop,target,reason,pnl_usd,r,commission_usd,qty").split(",")
    with (tmp_path / "paper_trades.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for k in range(30):  # 30 straight full losses
            w.writerow(["", "DEMO1", "B1", b1["id"], b1["key"], "champion", "ES=F", "MES 03-27", f"2026-12-{k % 28 + 1:02d}",
                        "long", "10:00:00", "10:30:00", 6000, 5990, 5990, 6030, "stop", -100, -1.0, 6, 4])
    rep = pc.compare(tmp_path, replay=False)
    assert "losing" in rep or "WORSE than the backtest" in rep
    assert (tmp_path / "compare.md").exists()


def test_kill_and_resume(tmp_path, capsys):
    pc.run_paper(argparse.Namespace(paper_cmd="kill", dir=str(tmp_path)))
    assert (tmp_path / "KILL").exists()
    pc.run_paper(argparse.Namespace(paper_cmd="status", dir=str(tmp_path)))
    assert "Kill switch: ON" in capsys.readouterr().out
    pc.run_paper(argparse.Namespace(paper_cmd="resume", dir=str(tmp_path)))
    assert not (tmp_path / "KILL").exists()
