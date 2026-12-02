"""Write the parity test input: synthetic sessions, many genomes and the Python sim's trades.

The C# harness (tools/parity) replays the same sessions through ninjatrader/BredBotCore.cs and
tools/parity/compare.py checks both produce the same trades. Run from the repo root:

    python tools/parity/dump.py parity_in.json            # synthetic prices, $100 risk a trade, 1:3 rule
    python tools/parity/dump.py parity_in.json yahoo      # real Yahoo bars (network)
    python tools/parity/dump.py parity_in.json synthetic 0 0   # one contract a trade, no reward:risk rule
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tradebot.breeder import genome as gm  # noqa: E402
from tradebot.breeder.contracts import CONTRACTS, NT_ROOT, hhmm  # noqa: E402
from tradebot.breeder.data import TREND_LOOKBACKS, _atr, synthetic  # noqa: E402
from tradebot.breeder.sim import simulate_session  # noqa: E402


def genomes(n_random: int = 400) -> list[dict]:
    rng = random.Random(2026)
    out = [{"id": f"textbook-{f}", "genes": gm.textbook(f, rng)} for f in gm.FAMILIES]
    for k in range(n_random):
        g = gm.random_genome(rng, gm.FAMILIES[k % 4])
        if k % 3 == 0:  # make trades likelier: wide windows, loose thresholds
            g.update(entry_start_min=0, entry_end_min=30, mom_threshold_atr=0.0, dev_k=1.2, or_min_atr=0.0,
                     or_max_atr=1.5, max_trades_day=3, pull_touch_atr=0.1)
        out.append({"id": f"random-{k}", "genes": g})
    for p in ("docs/breeder/latest.json", "docs/breeder-10k/latest.json"):
        f = Path(p)
        if f.exists():
            d = json.loads(f.read_text())
            if isinstance(d.get("champion"), dict):
                out.append({"id": "champion-" + f.parent.name, "genes": d["champion"]["genes"]})
    f = Path("docs/breeder-10k/hall_of_fame.json")
    if f.exists():
        for e in json.loads(f.read_text()).get("champions", []):
            out.append({"id": f"hof-{e['id']}", "genes": e["genes"]})
    return out


def daily_checks(rng: random.Random) -> list[dict]:
    out = []
    for n in (3, 14, 15, 16, 25, 40, 61, 70, 120):
        px, rows = 100.0, []
        for _ in range(n):
            o = px * (1 + rng.gauss(0, 0.003))
            c = o * (1 + rng.gauss(0, 0.01))
            rows.append([o, max(o, c) * (1 + abs(rng.gauss(0, 0.004))), min(o, c) * (1 - abs(rng.gauss(0, 0.004))), c])
            px = c
        trend = {str(lb): (rows[-1][3] / rows[-1 - lb][3] - 1) * 100 for lb in TREND_LOOKBACKS if len(rows) > lb}
        out.append({"daily": rows, "prev_close": rows[-1][3], "atr": _atr(rows[-30:]), "trend": trend})
    return out


def main(path: str, source: str = "synthetic", risk_usd: float = 100.0, min_rr: float = 3.0) -> None:
    if source == "yahoo":  # real bars (needs the network); CI runs both
        from tradebot.breeder.data import fetch_yahoo
        data = {k: v for k, v in fetch_yahoo(list(CONTRACTS), 5, "backtest_cache/futures").items() if v}
    else:
        data = synthetic(list(CONTRACTS), days=30, interval=5, seed=11)
    sessions = [s for ss in data.values() for s in ss]
    gs = genomes()
    trades = {}
    for g in gs:
        rows = []
        for s in sessions:
            if s.symbol in g["genes"]["symbols"]:
                for t in simulate_session(g["genes"], s, 1.0, risk_usd or None, None, min_rr or None):
                    rows.append({"symbol": t.symbol, "day": t.day, "dir": t.direction, "entry_t": t.entry_t,
                                 "exit_t": t.exit_t, "entry": t.entry, "exit": t.exit, "stop": t.stop,
                                 "target": t.target, "reason": t.reason, "pnl": t.pnl, "r": t.r, "qty": t.qty})
        trades[g["id"]] = rows
    specs = {sym: {"nt_root": NT_ROOT[sym], "tick": c.tick, "multiplier": c.multiplier,
                   "commission_rt": c.commission_rt, "open_min": hhmm(c.session_et[0]),
                   "close_min": hhmm(c.session_et[1])} for sym, c in CONTRACTS.items()}
    doc = {
        "interval": 5, "slip_ticks": 1.0, "risk_usd": risk_usd, "min_rr": min_rr, "specs": specs, "genomes": gs,
        "sessions": [{"symbol": s.symbol, "day": s.day.isoformat(), "t": s.t, "o": s.o, "h": s.h, "l": s.l,
                      "c": s.c, "v": s.v, "prev_close": s.prev_close, "atr": s.atr,
                      "trend": {str(k): v for k, v in s.trend.items()}} for s in sessions],
        "daily_checks": daily_checks(random.Random(5)),
        "expected": trades,
    }
    Path(path).write_text(json.dumps(doc))
    # The same genomes as a bots.txt, so the C# side also proves it reads the export format right.
    from tradebot.paper.commands import bots_txt
    txt = bots_txt([{"id": g["id"], "key": gm.key(g["genes"]), "status": "test", "genes": g["genes"],
                     "about": gm.describe(g["genes"]), "expect": None} for g in gs], 5,
                   {"risk_usd": risk_usd, "min_rr": min_rr, "bot_daily_loss_usd": 250.0})
    Path(path).with_suffix(".bots.txt").write_text(txt)
    n = sum(len(v) for v in trades.values())
    q = [t["qty"] for v in trades.values() for t in v]
    print(f"{len(gs)} genomes, {len(sessions)} sessions, {n} Python trades (risk ${risk_usd:g}, 1:{min_rr:g}; "
          f"contracts per trade {min(q, default=0)}-{max(q, default=0)}) -> {path}")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0] if a else "parity_in.json", a[1] if len(a) > 1 else "synthetic",
         float(a[2]) if len(a) > 2 else 100.0, float(a[3]) if len(a) > 3 else 3.0)
