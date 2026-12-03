"""promptdecay — show which fixtures got worse after a model change."""
from __future__ import annotations


def dropped(before: dict[str, float], after: dict[str, float]) -> list[str]:
    if not before:
        raise ValueError("before scores required")
    worse = []
    for name, score in before.items():
        if name not in after or after[name] < score:
            worse.append(name)
    return sorted(worse)
