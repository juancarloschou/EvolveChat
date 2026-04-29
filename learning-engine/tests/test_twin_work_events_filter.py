"""TCI.7 / ARQ §8.2 — learning-engine must cohort twin work events by reward_formula_id."""

from training.twin_work_events import (
    REWARD_FORMULA_V1,
    assert_homogeneous_reward_formula,
    filter_work_events_by_reward_formula,
    group_work_events_by_reward_formula_id,
)


def test_filter_keeps_only_matching_formula() -> None:
    events = [
        {"type": "a", "reward_formula_id": "twin_reward_v1", "reward_score": 0.5},
        {"type": "b", "reward_formula_id": "twin_reward_v2"},
        {"type": "c"},
    ]
    got = filter_work_events_by_reward_formula(events, REWARD_FORMULA_V1)
    assert len(got) == 1
    assert got[0]["type"] == "a"


def test_group_partitions_by_formula() -> None:
    events = [
        {"reward_formula_id": "twin_reward_v1"},
        {"reward_formula_id": "twin_reward_v1"},
        {"reward_formula_id": "twin_reward_v2"},
        {},
    ]
    g = group_work_events_by_reward_formula_id(events)
    assert len(g["twin_reward_v1"]) == 2
    assert len(g["twin_reward_v2"]) == 1
    assert len(g[""]) == 1


def test_assert_homogeneous_passes_single_formula() -> None:
    assert_homogeneous_reward_formula(
        [{"reward_formula_id": "twin_reward_v1"}, {"reward_formula_id": "twin_reward_v1"}],
        expected=REWARD_FORMULA_V1,
    )


def test_assert_homogeneous_raises_on_mix() -> None:
    try:
        assert_homogeneous_reward_formula(
            [
                {"reward_formula_id": "twin_reward_v1"},
                {"reward_formula_id": "twin_reward_v2"},
            ],
            expected=REWARD_FORMULA_V1,
        )
        assert False, "expected ValueError"
    except ValueError as e:
        assert "Mixed" in str(e)


def test_assert_homogeneous_raises_when_only_id_mismatches_expected() -> None:
    try:
        assert_homogeneous_reward_formula(
            [{"reward_formula_id": "twin_reward_v2"}],
            expected=REWARD_FORMULA_V1,
        )
        assert False, "expected ValueError"
    except ValueError as e:
        assert "Unexpected" in str(e)
