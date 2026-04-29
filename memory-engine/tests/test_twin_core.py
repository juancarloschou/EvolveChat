"""
Twin IA core unit tests (TCI.2, TCI.5, TCI.7).
"""

from twin.store import TwinStore


def test_ut7_1_secret_sanitizer_redacts_token_like_values() -> None:
    payload = {
        "file": "src/app.ts",
        "language": "ts",
        "token": "sk-THIS_SHOULD_NOT_PERSIST_1234567890",
        "feature": "abc",
        "custom": "drop_me",
    }
    clean = TwinStore._sanitize_payload(payload)
    # allowlist only
    assert "custom" not in clean
    # known field remains
    assert clean["file"] == "src/app.ts"
    # token-like value is redacted when provided on an allowed field
    clean2 = TwinStore._sanitize_payload({"feature": "token=ghp_123456789012345678901234"})
    assert clean2["feature"] == "[REDACTED_SECRET]"


def test_ut7_2_reward_bounds_and_formula_are_stable() -> None:
    good = TwinStore._score_reward({"outcome": "test_pass", "retry_count": 0})
    bad = TwinStore._score_reward({"outcome": "rollback", "retry_count": 4})
    neutral = TwinStore._score_reward({})
    for value in (good, bad, neutral):
        assert -1.0 <= value <= 1.0
    assert good > neutral > bad


def test_ut7_3_deterministic_procedural_aggregation_with_threshold() -> None:
    types = ["code_save", "test_run", "code_save", "build_run", "test_run", "test_run"]
    s1, stats1 = TwinStore._build_procedural_summary(types)
    s2, stats2 = TwinStore._build_procedural_summary(list(types))
    assert s1 == s2
    assert stats1 == stats2
    assert "test_run" in s1
    assert "build_run" not in s1  # threshold gate avoids noisy singletons
