"""
Twin work events — cohort helpers for learning-engine (TCI.7 / ARQ §8.2).

When any batch path consumes Mongo `work_events`, filter or group by
`reward_formula_id` so mixed formula cohorts do not corrupt training assumptions.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any

# Locked for Twin Core cycle (Architect 2026-04-24). v2 is future-only.
REWARD_FORMULA_V1 = "twin_reward_v1"


def filter_work_events_by_reward_formula(
    events: list[dict[str, Any]],
    formula_id: str = REWARD_FORMULA_V1,
) -> list[dict[str, Any]]:
    """Return only events whose stored formula id matches (string compare, exact)."""
    want = (formula_id or "").strip()
    out: list[dict[str, Any]] = []
    for e in events:
        fid = str(e.get("reward_formula_id") or "").strip()
        if fid == want:
            out.append(e)
    return out


def group_work_events_by_reward_formula_id(
    events: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    """Partition events by reward_formula_id (empty key for missing id)."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in events:
        fid = str(e.get("reward_formula_id") or "").strip() or ""
        groups[fid].append(e)
    return dict(groups)


def assert_homogeneous_reward_formula(
    events: list[dict[str, Any]],
    *,
    expected: str = REWARD_FORMULA_V1,
) -> None:
    """
    Raise ValueError if the batch mixes reward_formula_id values or contains
    rows outside the expected cohort (strict consumer guard).
    """
    ids = {str(e.get("reward_formula_id") or "").strip() for e in events}
    ids.discard("")
    if not ids:
        return
    if len(ids) > 1:
        raise ValueError(f"Mixed reward_formula_id in cohort: {sorted(ids)}")
    only = ids.pop()
    if only and only != expected:
        raise ValueError(f"Unexpected reward_formula_id: {only!r} (expected {expected!r})")
