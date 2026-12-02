"""Hall of fame: every run's champion is kept, and re-tested on each new run.

A run breeds from scratch, so without this the old champions vanish. The hall
file (JSON, one entry per distinct champion) lives next to the lab's results.
On each run, every past champion is replayed with its exact genes on the new
run's data:

- on the new run's train / validate / holdout days, so it can be compared
  side by side with the new champion, and
- on the days AFTER its own data ended ("since crowned"). Those are the only
  days that are truly new to it: Yahoo keeps ~60 days, so a run a week later
  shares most of its days with the old one, and the old champion was bred on
  some of them. The since-crowned number is the honest one for an old champion.

Re-tests use the current run's rules: with a reward:risk minimum, an older
champion's smaller target is raised to it. Nothing in the hall feeds back
into breeding or picking the new champion.
"""

from __future__ import annotations

import json
from pathlib import Path

from . import genome as gm
from .evolve import Breeder, _slim
from .sim import metrics


def load(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.exists():
        return []
    return json.loads(p.read_text()).get("champions", [])


def save(path: str | Path, entries: list[dict]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    keep = [{k: v for k, v in e.items() if k != "now"} for e in entries]
    p.write_text(json.dumps({"champions": keep}, indent=1, default=str))


def entry_from_report(rep: dict) -> dict:
    """The hall entry for a finished run's champion (as stored in latest.json)."""
    c, m = rep["champion"], rep["meta"]
    return {"key": gm.key(c["genes"]), "id": c["id"], "family": c["family"], "about": c["about"],
            "genes": c["genes"], "crowned": rep["created"], "data_from": m["first_day"], "data_to": m["last_day"],
            "times_crowned": 1,
            "at_crowning": {k: c.get(k) for k in ("train", "validate", "holdout")}}


def add(entries: list[dict], new: dict) -> list[dict]:
    """Add a run's champion. The same genes crowned again count as one entry."""
    for e in entries:
        if e["key"] == new["key"]:
            e["times_crowned"] = e.get("times_crowned", 1) + 1
            e["crowned"], e["data_to"] = new["crowned"], new["data_to"]
            e["at_crowning"] = new["at_crowning"]
            return entries
    return entries + [new]


def retest(entries: list[dict], br: Breeder) -> list[dict]:
    """Replay each past champion on this run's days. Adds `now` to each entry."""
    all_days = br.train | br.val | br.hold
    for e in entries:
        g = e["genes"]
        fresh = {d for d in all_days if d.isoformat() > e["data_to"]}
        now = {k: _slim(metrics(br._run(g, days)), bool(br.opts.risk_usd))
               for k, days in (("train", br.train), ("validate", br.val), ("holdout", br.hold))}
        now["since"] = _slim(metrics(br._run(g, fresh)), bool(br.opts.risk_usd)) if fresh else None
        now["since_days"] = len(fresh)
        now["missing"] = [s for s in g["symbols"] if s not in br.data]
        e["now"] = now
    return entries
