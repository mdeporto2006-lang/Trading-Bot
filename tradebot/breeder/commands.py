"""`breed` command: evolve futures day-trading bots and report honestly."""

from __future__ import annotations

import sys
from dataclasses import replace

from . import checkpoint, hall, tree
from .contracts import UNIVERSE
from .data import fetch_yahoo, shuffled, synthetic
from .evolve import Breeder, BreedOptions
from .report import build, save
from .sim import MAX_QTY

def account_warnings(account: float, risk: float) -> list[str]:
    return [
        f"Account: every bot starts with ${account:,.0f} and risks ${risk:,.0f} a trade (1R = ${risk:,.0f}). "
        f"Each trade buys as many whole contracts as fit so that a stop-out, including commission and one tick of "
        f"slippage, costs at most ${risk:,.0f} (max {MAX_QTY} contracts). Setups where even one contract risks more are "
        "skipped, so some bots trade less here than in the first lab.",
        "No compounding: the risk stays the same dollar amount however the balance moves. Every split (train, "
        f"validate, holdout) starts again from ${account:,.0f}, so the holdout balance is the honest one.",
        "Several instruments can be in a trade at once, each risking the full amount: on a bad day the account can "
        f"lose a few times ${risk:,.0f}. Margin is not modelled; {MAX_QTY} micro contracts need a broker with low day-trade margins.",
        "A stop that the price gaps through fills at the open, so a single loss can be bigger than the risk amount.",
    ]


WARNINGS = [
    "Free data is short: Yahoo keeps 5-minute bars for ~60 days (about 40 sessions) and 1-minute bars for ~30 days. "
    "That is a few weeks of one market regime; a bot bred on it can be luck.",
    "Continuous front-month prices: contract roll days can show a jump.",
    "Fills are simulated on bars: stop first if a bar hits both, targets need a trade through by one tick, "
    "1 tick slippage on stops and market orders. Real fills can be worse in fast markets.",
    "Each instrument trades one contract independently; no portfolio margin or overlap limits.",
    "Alpaca does not trade futures. Trading these bots live needs a futures broker (e.g. Interactive Brokers, "
    "Tradovate, NinjaTrader), and they should be paper traded first.",
    "Strategy families are public, documented types (opening range breakout, VWAP reversion, intraday momentum, "
    "trend following). They are not any bank's proprietary strategies, which aren't public.",
]


def add_parser(sub) -> None:
    p = sub.add_parser("breed", help="evolve futures day-trading bots (rules only, no API costs, no orders)")
    p.add_argument("--source", choices=["yahoo", "synthetic"], default="yahoo")
    p.add_argument("--symbols", nargs="*", default=UNIVERSE)
    p.add_argument("--interval", type=int, choices=[1, 5], default=5, help="bar size in minutes (5m: ~60 days, 1m: ~30)")
    p.add_argument("--population", type=int, default=100)
    p.add_argument("--generations", type=int, default=50)
    p.add_argument("--seeds", type=int, default=3, help="independent breeding runs; the champion is picked by VALIDATE")
    p.add_argument("--min-trades", type=int, default=30, help="trades needed on TRAIN to count as passing")
    p.add_argument("--target", type=float, default=0.60, help="win rate goal")
    p.add_argument("--no-null", action="store_true", help="skip the luck test on scrambled prices")
    p.add_argument("--account", type=float, default=None,
                   help="$10k lab: starting balance in dollars (needs --risk). Results are shown as an account.")
    p.add_argument("--risk", type=float, default=None,
                   help="$10k lab: dollars risked per trade; trades are sized in whole contracts to fit (1R = this)")
    p.add_argument("--require-win-rate", action="store_true",
                   help="make --target a hard bar: bots at or above it outrank all others, and the verdict is pass/fail")
    p.add_argument("--min-rr", type=float, default=None,
                   help="reward-to-risk rule: every trade's target at least this many times its risk (2 = 1:2)")
    p.add_argument("--tree", default=None,
                   help="tree archive: one family tree that keeps growing across every run (use with --checkpoint)")
    p.add_argument("--live-base", action="append", default=[],
                   help="URL folder where scheduled runs publish latest.json/status.json; the lab page polls it")
    p.add_argument("--live-every", type=int, default=15, help="minutes between scheduled runs (shown on the page)")
    p.add_argument("--hall", default=None,
                   help="hall of fame file: keeps every run's champion and re-tests them all on this run's data")
    p.add_argument("--checkpoint", default=None,
                   help="checkpoint file: continue breeding from the last run's population, then save this run's")
    p.add_argument("--cache", default="backtest_cache/futures")
    p.add_argument("--out", default="breeder_runs")


def _summ(b: Breeder, sel: dict, seed: int) -> dict:
    c = b.bots[sel["champion"]]
    return {"seed": seed, "id": c["id"], "family": c["family"], "about": c["about"], "train": c["train"],
            "validate": c.get("validate"), "holdout": c.get("holdout"), "val_passes": c.get("val_passes"),
            "val_fitness": c.get("val_fitness")}


def run_breed(args) -> None:
    say = lambda s: print(s, file=sys.stderr, flush=True)
    if args.source == "yahoo":
        data = fetch_yahoo(args.symbols, args.interval, args.cache)
    else:
        data = synthetic(args.symbols, days=40, interval=args.interval)
    data = {k: v for k, v in data.items() if v}
    if not data:
        sys.exit("No futures data came back. See the log above.")
    days = sorted({s.day for ss in data.values() for s in ss})
    say(f"{len(days)} sessions {days[0]} → {days[-1]} on {', '.join(data)}")
    if (args.account is None) != (args.risk is None):
        sys.exit("--account and --risk go together (for example --account 10000 --risk 100)")
    opts = BreedOptions(population=args.population, generations=args.generations, min_trades=args.min_trades,
                        target_win_rate=args.target, risk_usd=args.risk, account=args.account, min_rr=args.min_rr,
                        win_bar=args.require_win_rate)
    ck = checkpoint.load(args.checkpoint) if args.checkpoint else None
    offset = ck["generations_total"] if ck else 0
    if ck:
        say(f"Continuing from checkpoint: {offset} generations bred so far, ancestors trained through "
            f"{ck['bred_through']}; validate and holdout use only later days")
    runs = []
    for k in range(args.seeds):
        say(f"--- breeding run {k + 1}/{args.seeds} (seed {k + 1}) ---")
        b = Breeder(data, replace(opts, seed=k + 1), progress=say, start=checkpoint.starts(ck, k),
                    gen_offset=offset, bred_through=ck["bred_through"] if ck else None,
                    next_n=(ck or {}).get("next_n", 0))
        b.evolve()
        sel = b.select()
        runs.append((b, sel, _summ(b, sel, k + 1)))
    main, sel, _ = max(runs, key=lambda r: (bool(r[2]["val_passes"]), r[2]["val_fitness"]))
    null = None
    if not args.no_null:
        say("--- luck test: same breeder on scrambled prices ---")
        nb = Breeder(shuffled(data), replace(opts, seed=1), progress=say)
        nb.evolve()
        nsel = nb.select()
        best_wr = max((x["train"]["win_rate"] for x in nb.bots.values() if x["passes"]), default=None)
        null = {"champion": _summ(nb, nsel, 1), "best_train_win_rate": best_wr,
                "passing_bots": sum(1 for x in nb.bots.values() if x["passes"]), "bots": len(nb.bots)}
    warns = WARNINGS
    if args.risk:
        warns = account_warnings(args.account, args.risk) + [w for w in WARNINGS if not w.startswith("Each instrument")]
    meta = {"source": args.source, "interval": args.interval, "symbols": list(data),
            "sessions": len(days), "first_day": days[0].isoformat(), "last_day": days[-1].isoformat(),
            "warnings": warns + (["SYNTHETIC DATA: made-up prices. Says nothing about real markets."]
                                 if args.source == "synthetic" else [])}
    if args.live_base:
        meta["live"] = {"bases": args.live_base, "every_min": args.live_every}
    if args.min_rr:
        meta["warnings"] = [f"Reward-to-risk rule 1:{args.min_rr:g}: every trade aims for at least {args.min_rr:g}× what it risks "
                 + (f"(risk ${args.risk:,.0f}, aim for ${args.risk * args.min_rr:,.0f}+). " if args.risk else "")
                 + "Targets below that are raised; a VWAP target that "
                 "is too close means no trade. Breakeven, trailing and time stops can still close a trade early. "
                 f"With a 1:{args.min_rr:g} target a bot breaks even at about a {100 / (1 + args.min_rr):.0f}% win rate, "
                 "so win rates are lower than in tiny-target bots; profit per trade is what matters."] + meta["warnings"]
        meta["min_rr"] = args.min_rr
    if args.risk:
        meta["account"] = {"start": args.account, "risk": args.risk, "max_qty": MAX_QTY}
    if args.checkpoint:
        meta["checkpoint"] = {"continued": bool(ck), "gen_offset": offset, "bred_through": ck["bred_through"] if ck else None,
                              "history": (ck or {}).get("history", [])}
    rep = build(main, sel, [r[2] for r in runs], null, meta)
    if args.tree:
        arch = tree.merge(tree.load(args.tree), main, [e["id"] for e in rep.get("hall_of_fame") or []]
                          + [rep["champion"]["id"]], rep["created"])
        tree.save(args.tree, arch)
        rep["tree"] = arch
        say(f"Tree archive: {len(arch['bots'])} bots over {len(arch['gens'])} generations "
            f"({arch['pruned']} long-extinct dead ends pruned)")
    if args.checkpoint:
        new = checkpoint.save(args.checkpoint, ck, [(k + 1, r[0]) for k, r in enumerate(runs)], rep["created"],
                              args.generations, main)
        rep["meta"]["checkpoint"]["generations_total"] = new["generations_total"]
        rep["meta"]["checkpoint"]["history"] = new["history"]
        say(f"Checkpoint saved: {new['generations_total']} generations in total ({args.checkpoint})")
    if args.hall:
        say(f"--- hall of fame: re-testing past champions ({args.hall}) ---")
        entries = hall.add(hall.load(args.hall), hall.entry_from_report(rep))
        rep["hall_of_fame"] = hall.retest(entries, main)
        hall.save(args.hall, entries)
    paths = save(rep, args.out)
    print((paths["md"]).read_text())
    say(f"Saved {', '.join(str(p) for p in paths.values())}")
