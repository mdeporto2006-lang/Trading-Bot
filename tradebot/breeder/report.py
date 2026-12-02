"""Turn breeder runs into one JSON file, a plain-English verdict, a markdown
summary, and a self-contained HTML page with the family tree."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import genome as gm
from .contracts import CONTRACTS
from .evolve import Breeder, ci95

STATIC = Path(__file__).parent / "static"


def _pct(x: float | None) -> str:
    return "-" if x is None else f"{x * 100:.0f}%"


def _line(name: str, m: dict | None) -> str:
    if not m or not m.get("trades"):
        return f"| {name} | 0 | - | - | - | - |"
    lo, hi = ci95(m["wins"], m["trades"])
    return (f"| {name} | {m['trades']} | {_pct(m['win_rate'])} ({_pct(lo)}–{_pct(hi)}) | {m['exp_r']:+.3f}R | "
            f"{m['pf']:.2f} | {m['total_r']:+.1f}R (${m['total_usd']:+,.0f}) |")


def _usd(x: float) -> str:
    return f"{'-' if x < 0 else '+'}${abs(x):,.0f}"


def _bal(acct: dict, m: dict | None) -> str:
    end = acct["start"] + (m or {}).get("total_usd", 0.0)
    return f"${end:,.0f}"


def verdict(champ: dict, target: float, min_hold: int, null: dict | None, acct: dict | None = None) -> dict:
    h = champ.get("holdout") or {}
    tr, va = champ["train"], champ.get("validate") or {}
    n = h.get("trades", 0)
    lo, hi = ci95(h.get("wins", 0), n)
    money = n > 0 and h["exp_r"] > 0 and h["pf"] > 1
    reached = n >= min_hold and h.get("win_rate", 0) >= target and money
    lines = []
    lines.append(f"In-sample (TRAIN, the days it was bred on): {_pct(tr['win_rate'])} win rate over "
                 f"{tr['trades']} trades, {tr['exp_r']:+.3f}R per trade.")
    if va:
        lines.append(f"VALIDATE (used to pick the champion): {_pct(va['win_rate'])} over {va['trades']} trades, "
                     f"{va['exp_r']:+.3f}R per trade.")
    lines.append(f"HOLDOUT (never seen, the honest number): {_pct(h.get('win_rate'))} over {n} trades, "
                 f"{h.get('exp_r', 0):+.3f}R per trade, profit factor {h.get('pf', 0):.2f}. "
                 f"With only {n} trades the true win rate could be anywhere from {_pct(lo)} to {_pct(hi)} (95% range).")
    if reached and lo >= target and n >= 100:
        head = f"Reached {_pct(target)}+ out of sample on {n} holdout trades, with the 95% range above {_pct(target)}."
    elif reached:
        head = (f"Hit {_pct(target)}+ on days it never saw ({_pct(h['win_rate'])} over {n} trades, "
                f"{h['exp_r']:+.2f}R a trade), but {n} trades over a few weeks is not proof: the 95% range runs "
                f"{_pct(lo)}–{_pct(hi)}. A candidate to paper trade, not a proven bot.")
    elif money:
        head = (f"Did not reach {_pct(target)} out of sample. The champion made money on the holdout "
                f"({h['exp_r']:+.3f}R per trade) at a {_pct(h['win_rate'])} win rate.")
    else:
        head = (f"Did not reach {_pct(target)} out of sample, and the champion lost money on the holdout. "
                "Its in-sample edge did not survive new days.")
    if null:
        nc = null.get("champion") or {}
        nt, nh = nc.get("train") or {}, nc.get("holdout") or {}
        lines.append(f"Luck test: the same breeder run on scrambled prices (all real patterns destroyed) still "
                     f"bred a {_pct(nt.get('win_rate'))} in-sample bot ({nt.get('exp_r', 0):+.3f}R over "
                     f"{nt.get('trades', 0)} trades), which then "
                     + (f"did {_pct(nh['win_rate'])} ({nh['exp_r']:+.3f}R) over {nh['trades']} trades on its holdout. "
                        if nh.get("trades") else "made no trades on its holdout. ")
                     + "That is what luck alone can do in-sample, so only the holdout number counts.")
    if acct:
        start, risk = acct["start"], acct["risk"]
        parts = []
        for name, m in (("train", tr), ("validate", va), ("holdout", h)):
            if m and m.get("trades"):
                parts.append(f"{name} {_bal(acct, m)} ({_usd(m['total_usd'])}, worst drawdown "
                             f"-${m.get('max_dd_usd', 0):,.0f})")
        lines.insert(0, f"Account: ${start:,.0f} to start, ${risk:,.0f} risked a trade (1R = ${risk:,.0f}), "
                        f"sized in whole contracts. Each split starts again at ${start:,.0f}. Ending balance: "
                        + "; ".join(parts) + ".")
        if n:
            head = (f"${start:,.0f} became {_bal(acct, h)} on the never-seen holdout days "
                    f"({_usd(h['total_usd'])} over {n} trades). ") + head
    s2 = champ.get("holdout_2tick")
    if s2 and s2.get("trades"):
        lines.append(f"Stress test, holdout with double slippage (2 ticks a fill): {_pct(s2['win_rate'])}, "
                     f"{s2['exp_r']:+.3f}R per trade, profit factor {s2['pf']:.2f}"
                     + (f", balance {_bal(acct, s2)}." if acct else "."))
    return {"headline": head, "reached": reached, "solid": reached and lo >= target and n >= 100, "lines": lines,
            "holdout_ci95": [lo, hi]}


def _strip(b: dict, keep_genes: bool) -> dict:
    out = {k: b[k] for k in ("id", "gen", "parents", "how", "family", "fitness", "passes",
                             "alive_until", "children") if k in b}
    t = b["train"]
    out["t"] = {"n": t["trades"], "wr": t["win_rate"], "er": t["exp_r"], "pf": t["pf"]}
    for k in ("finalist", "champion", "on_champion_line", "val_fitness", "val_passes", "validate", "holdout",
              "holdout_2tick", "eq", "eq_val", "eq_hold"):
        if k in b:
            out[k] = b[k]
    if keep_genes:
        out.update(genes=b["genes"], about=b["about"], mutations=b["mutations"], train=b["train"],
                   elite_gens=b["elite_gens"])
    else:  # keep the file small: a sentence instead of every gene
        out["about"] = b["about"]
        out["mutations"] = b["mutations"][:4]
    return out


def build(main: Breeder, sel: dict, seeds: list[dict], null: dict | None, meta: dict) -> dict:
    champ = main.bots[sel["champion"]]
    notable = {bid for bid, b in main.bots.items()
               if b.get("finalist") or b.get("on_champion_line") or b["how"] == "textbook"}
    bots = [_strip(b, bid in notable) for bid, b in main.bots.items()]
    gens = main.generations  # each keeps its population list: the arena replays it
    acct = meta.get("account")
    v = verdict(champ, main.opts.target_win_rate, main.min_hold, null, acct)
    if main.opts.win_bar:
        rr = meta.get("min_rr")
        h = champ.get("holdout") or {}
        rr_ok = True  # the RR rule is enforced on every trade, so any champion meets it
        bar = (f"{_pct(main.opts.target_win_rate)}+ win rate" + (f" with 1:{rr:g} reward:risk" if rr else "")
               + " on never-seen days")
        v["bar"] = {"win_rate": main.opts.target_win_rate, "min_rr": rr, "passed": bool(v["reached"] and rr_ok),
                    "text": bar}
        v["lines"].insert(0, (f"YOUR BAR, {bar}: PASSED on {h.get('trades', 0)} holdout trades. Still a small sample: "
                              "paper trade it before trusting it." if v["reached"] else
                              f"YOUR BAR, {bar}: NOT MET. On the holdout the champion won "
                              f"{_pct(h.get('win_rate'))} of {h.get('trades', 0)} trades"
                              f"{'' if h.get('exp_r', 0) > 0 else ' and lost money'}"
                              + (f", but {h.get('trades', 0)} trades is fewer than the {main.min_hold} needed to count"
                                 if h.get("trades", 0) < main.min_hold and h.get("win_rate", 0) >= main.opts.target_win_rate
                                 and h.get("exp_r", 0) > 0 else "")
                              + ". Nothing is loosened to make it pass."))
    ckm = meta.get("checkpoint")
    if ckm and ckm.get("continued"):
        g0, g1 = ckm["gen_offset"], ckm["gen_offset"] + main.opts.generations
        v["lines"].insert(0, f"Continued from the last run's checkpoint: this run bred generations {g0}–{g1} on top of "
                             f"the {g0} already bred. The bloodlines trained on days up to {ckm['bred_through']}, so "
                             "validate and holdout only use days after that. More generations always push the train "
                             "numbers up; only the holdout shows whether the bots actually got better.")
    elif ckm:
        v["lines"].insert(0, "First run of this bloodline: bred from textbook and random bots. Its final population is "
                             "saved as a checkpoint, and the next run continues breeding from it.")
    textbook = [{"id": b["id"], "family": b["family"], "about": b["about"], "train": b["train"],
                 "validate": b.get("validate"), "holdout": b.get("holdout")}
                for b in main.bots.values() if b["how"] == "textbook"]
    return {
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "meta": meta | {"days": main.days(), "min_trades": {"train": main.opts.min_trades,
                                                             "validate": main.min_val, "holdout": main.min_hold},
                        "gen_offset": main.gen_offset,
                        "options": {k: x for k, x in main.opts.__dict__.items()
                                    if (x is not None and x is not False) or k not in ("risk_usd", "account", "min_rr", "win_bar")},
                        "contracts": {s: c.__dict__ for s, c in CONTRACTS.items() if s in main.universe},
                        "families": list(gm.FAMILIES)},
        "verdict": v,
        "champion": _strip(champ, True) | {"trades": sel["champion_trades"]}
        | ({"skipped": sel["champion_skipped"]} if "champion_skipped" in sel else {}),
        "lineage": sel["lineage"],
        "finalists": [_strip(main.bots[b], True) for b in sel["finalists"]],
        "textbook": textbook,
        "generations": gens,
        "bots": bots,
        "seeds": seeds,
        "null": null,
    }


def _acct_line(name: str, m: dict | None, acct: dict) -> str:
    if not m or not m.get("trades"):
        return f"| {name} | 0 | - | ${acct['start']:,.0f} | - | - |"
    lo, hi = ci95(m["wins"], m["trades"])
    return (f"| {name} | {m['trades']} | {_pct(m['win_rate'])} ({_pct(lo)}–{_pct(hi)}) | {_bal(acct, m)} | "
            f"{_usd(m['total_usd'])} ({m['total_r']:+.1f}R) | -${m.get('max_dd_usd', 0):,.0f} |")


def markdown(rep: dict) -> str:
    c, v, m = rep["champion"], rep["verdict"], rep["meta"]
    d = m["days"]
    acct = m.get("account")
    title = f"Bot breeder, ${acct['start']:,.0f} account" if acct else "Bot breeder"
    out = [f"## {title}: {v['headline']}", ""]
    out += [f"**Champion {c['id']}** ({c['family']}): {c['about']}", ""]
    if acct:
        out += [f"| Split | Trades | Win rate (95% range) | Balance from ${acct['start']:,.0f} | P&L | Worst drawdown |",
                "|---|---|---|---|---|---|",
                _acct_line(f"Train {d['train'][0]}→{d['train'][-1]} ({len(d['train'])} days)", c["train"], acct),
                _acct_line(f"Validate {d['validate'][0]}→{d['validate'][-1]} ({len(d['validate'])} days)",
                           c.get("validate"), acct),
                _acct_line(f"**Holdout** {d['holdout'][0]}→{d['holdout'][-1]} ({len(d['holdout'])} days)",
                           c.get("holdout"), acct),
                ""]
    else:
        out += ["| Split | Trades | Win rate (95% range) | Per trade | Profit factor | Total |",
                "|---|---|---|---|---|---|",
                _line(f"Train {d['train'][0]}→{d['train'][-1]} ({len(d['train'])} days)", c["train"]),
                _line(f"Validate {d['validate'][0]}→{d['validate'][-1]} ({len(d['validate'])} days)", c.get("validate")),
                _line(f"**Holdout** {d['holdout'][0]}→{d['holdout'][-1]} ({len(d['holdout'])} days)", c.get("holdout")),
                ""]
    out += [f"- {x}" for x in v["lines"]]
    out += ["", "### Textbook versions (generation 0, no breeding)", "",
            "| Family | Train | Validate | Holdout |", "|---|---|---|---|"]
    for t in rep["textbook"]:
        f = lambda x: "-" if not x or not x["trades"] else (
            f"{_pct(x['win_rate'])}, {_usd(x['total_usd'])}, n={x['trades']}" if acct
            else f"{_pct(x['win_rate'])}, {x['exp_r']:+.2f}R, n={x['trades']}")
        out.append(f"| {t['family']} | {f(t['train'])} | {f(t.get('validate'))} | {f(t.get('holdout'))} |")
    if rep.get("seeds") and len(rep["seeds"]) > 1:
        out += ["", "### Every breeding run (different random seeds)", "",
                "| Seed | Champion | Train | Validate | Holdout |", "|---|---|---|---|---|"]
        for s in rep["seeds"]:
            f = lambda x: "-" if not x or not x["trades"] else (
            f"{_pct(x['win_rate'])}, {_usd(x['total_usd'])}, n={x['trades']}" if acct
            else f"{_pct(x['win_rate'])}, {x['exp_r']:+.2f}R, n={x['trades']}")
            out.append(f"| {s['seed']} | {s['family']} | {f(s['train'])} | {f(s['validate'])} | {f(s['holdout'])} |")
    hof = rep.get("hall_of_fame") or []
    if hof:
        cur = gm.key(c["genes"])
        g = lambda x: "-" if not x or not x.get("trades") else (
            f"{_pct(x['win_rate'])}, {_usd(x['total_usd'])}, n={x['trades']}" if acct
            else f"{_pct(x['win_rate'])}, {x['exp_r']:+.2f}R, n={x['trades']}")
        out += ["", "### Hall of fame (every run's champion, re-tested on this run's data)", "",
                "Since crowned = only the days after that champion's own data ended: the honest test of an old champion. "
                "Re-tests use this run's rules (a reward:risk minimum raises older champions' targets).",
                "", "| Champion | Crowned | Holdout when crowned | Since crowned | This run's holdout |",
                "|---|---|---|---|---|"]
        for e in hof:
            now = e.get("now") or {}
            since = (f"{g(now.get('since'))} ({now.get('since_days', 0)} days)" if now.get("since_days")
                     else "no new days yet")
            name = f"{e['id']} {e['family']}" + (" (this run)" if e["key"] == cur else "")
            out.append(f"| {name} | {e['crowned'][:10]}, x{e.get('times_crowned', 1)} | "
                       f"{g(e['at_crowning'].get('holdout'))} | {since} | {g(now.get('holdout'))} |")
    out += ["", f"Data: {m['source']} {m['interval']}-minute bars, {', '.join(m['symbols'])}. "
            f"{len(rep['bots'])} bots bred over {len(rep['generations']) - 1} generations. "
            "Costs: 1 tick slippage on stops and market fills, round-trip commission per contract. "
            + (f"Sized to risk ${acct['risk']:,.0f} a trade in whole contracts. " if acct else "") +
            "A win is a trade with P&L above zero after costs."]
    out += [f"- {w}" for w in m.get("warnings", [])]
    return "\n".join(out) + "\n"


def html(rep: dict) -> str:
    page = (STATIC / ("breeder_10k.html" if rep["meta"].get("account") else "breeder.html")).read_text()
    data = json.dumps(rep, separators=(",", ":"), default=str).replace("</", "<\\/")
    return page.replace("/*BREEDER_DATA*/null", data, 1)


def save(rep: dict, out_dir: str | Path) -> dict[str, Path]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = {"json": out / "latest.json", "md": out / "summary.md", "html": out / "tree.html"}
    paths["json"].write_text(json.dumps(rep, separators=(",", ":"), default=str))
    paths["md"].write_text(markdown(rep))
    paths["html"].write_text(html(rep))
    # tiny file the live page polls to learn a newer run exists before downloading latest.json
    ck = rep["meta"].get("checkpoint") or {}
    paths["status"] = out / "status.json"
    paths["status"].write_text(json.dumps({
        "created": rep["created"], "champion": rep["champion"]["id"], "headline": rep["verdict"]["headline"],
        "generations_total": ck.get("generations_total", len(rep["generations"]) - 1)}))
    return paths
