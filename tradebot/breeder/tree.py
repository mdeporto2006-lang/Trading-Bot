"""The ever-growing family tree: every run's bots added to one archive.

Each run keeps the carried-over bots' ids (see checkpoint.py), so the archive
is one continuous tree across every run. There is no generation cap. To keep
the file small enough to load in a browser as it grows for weeks, branches
that died out long ago are pruned, the way an evolutionary tree only draws
lineages that left descendants:

- always kept: the living population, every ancestor of a living bot, every
  hall-of-fame champion and its whole bloodline, and every finalist;
- bots that had children but whose line has since died out: kept for the
  last `recent` generations;
- childless dead ends: kept for the last `recent_dead` generations;
- anything older that left no living line is dropped and counted in
  `pruned`. Descriptions are kept only for bots on a living or champion line.

Each bot is stored compactly: id, birth generation, parents, how it was born,
family, fitness, last generation alive, children, passes, train numbers.
"""

from __future__ import annotations

import json
from pathlib import Path


def load(path: str | Path) -> dict:
    p = Path(path)
    if p.exists():
        return json.loads(p.read_text())
    return {"bots": {}, "gens": [], "pruned": 0, "runs": []}


def save(path: str | Path, arch: dict) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(arch, separators=(",", ":"), default=str))


def _compact(b: dict, off: int) -> dict:
    t = b["train"]
    c = {"g": b["gen"] + off, "p": b["parents"], "h": b["how"], "f": b["family"], "fit": b["fitness"],
         "a": b["alive_until"] + off, "c": b["children"], "ok": b["passes"],
         "t": [t["trades"], round(t["win_rate"], 3), round(t["exp_r"], 3)], "about": b["about"]}
    if b.get("mutations"):
        c["m"] = b["mutations"][:3]
    return c


def _slim_old(b: dict) -> None:
    b.pop("about", None)
    b.pop("m", None)


def merge(arch: dict, br, champion_ids: list[str], created: str, recent: int = 200, recent_dead: int = 30) -> dict:
    """Add a finished run (Breeder `br`, after select()) to the archive, then prune."""
    off = br.gen_offset
    bots = arch["bots"]
    for bid, b in br.bots.items():
        if b["how"] == "checkpoint" and bid in bots:  # the same bot, still alive: extend it
            old = bots[bid]
            old["a"] = max(old["a"], b["alive_until"] + off)
            old["c"] += b["children"]
            old["fit"], old["ok"] = b["fitness"], b["passes"]
            t = b["train"]
            old["t"] = [t["trades"], round(t["win_rate"], 3), round(t["exp_r"], 3)]
        else:
            bots[bid] = _compact(b, off)
    for g in br.generations:
        if g["gen"] == 0 and arch["gens"]:
            continue  # generation 0 of a continued run is the last run's final generation
        arch["gens"].append({"gen": g["gen"] + off, "best_fitness": g["best_fitness"],
                             "best_win_rate": g["best_win_rate"], "passing": g["passing"],
                             "n": len(g["population"]), "families": g["families"]})
    arch["runs"].append({"run": created, "from_gen": off, "to_gen": off + br.opts.generations})
    living = set(br.final_pop) | {b["id"] for b in br.bots.values() if b.get("finalist")} | set(champion_ids)
    keep: set[str] = set()
    stack = [x for x in living if x in bots]
    while stack:
        x = stack.pop()
        if x in keep:
            continue
        keep.add(x)
        stack.extend(p for p in bots[x]["p"] if p in bots)
    newest = off + br.opts.generations
    drop = [bid for bid, b in bots.items() if bid not in keep
            and b["a"] < newest - (recent if b["c"] else recent_dead)]
    for bid in drop:
        del bots[bid]
    arch["pruned"] = arch.get("pruned", 0) + len(drop)
    for bid, b in bots.items():  # parents that were pruned are no longer drawn
        b["p"] = [p for p in b["p"] if p in bots]
        if bid not in keep:
            _slim_old(b)
    arch["living"] = sorted(set(br.final_pop))
    arch["champions"] = [c for c in champion_ids if c in bots]
    return arch
