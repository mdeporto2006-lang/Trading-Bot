"""Checkpoints: each run picks up where the last one stopped.

Without a checkpoint every run starts again from textbook and random bots. With
one, the last run's final population (every breeding run's, one per seed) is
carried over as generation 0 and bred for another N generations, so the
bloodlines keep improving across runs.

Honesty rules that come with it:
- `bred_through` is the last day any ancestor in the checkpoint was trained on.
  The next run only validates and tests on days after it, so the holdout stays
  days the whole bloodline has never seen. (Yahoo's window only moves forward,
  so normally nothing has to be dropped; the guard is there for when it would.)
- Breeding longer fits the training days harder. More generations make the
  train numbers climb; only the holdout says whether the bots actually improved.
"""

from __future__ import annotations

import json
from pathlib import Path


def load(path: str | Path) -> dict | None:
    p = Path(path)
    if not p.exists():
        return None
    return json.loads(p.read_text())


def starts(ck: dict | None, seed_index: int) -> list[dict]:
    """The genomes breeding run `seed_index` continues from."""
    if not ck or not ck.get("runs"):
        return []
    runs = ck["runs"]
    return runs[seed_index % len(runs)]["population"]


def save(path: str | Path, ck: dict | None, runs: list, created: str, gens: int) -> dict:
    """runs: [(seed, Breeder)] after evolve(). Returns the new checkpoint."""
    prev = ck or {}
    offset = prev.get("generations_total", 0)
    trained = [max(b.train) for _, b in runs if b.train]
    bred_through = max([d.isoformat() for d in trained] + ([prev["bred_through"]] if prev.get("bred_through") else []))
    first = runs[0][1]
    new = {
        "generations_total": offset + gens,
        "bred_through": bred_through,
        "history": prev.get("history", []) + [{
            "run": created, "from_gen": offset, "to_gen": offset + gens,
            "train_days": [min(first.train).isoformat(), max(first.train).isoformat()] if first.train else None,
            "continued": bool(prev),
        }],
        "runs": [{"seed": seed, "population": [b.bots[x]["genes"] for x in b.final_pop]} for seed, b in runs],
    }
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(new, separators=(",", ":"), default=str))
    return new
