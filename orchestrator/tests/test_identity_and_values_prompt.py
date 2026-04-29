"""
Unit tests for O2.1, O2.2 and O2.3: identity, value rules and prompt tuning rules in system prompt.
Traceability: # US2.3, # US4.1, # US4.2, # US3.4
"""
import pytest
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

# Import app and prompt builders after we may patch deps
import main as main_module


def test_build_system_prompt_contains_identity() -> None:
    """System prompt includes name, mission, tone, personality_traits (O2.1)."""
    identity = {
        "name": "EvolveChat",
        "mission": "Help humans grow without harming them",
        "tone": "wise, approachable, honest",
        "personality_traits": ["curious", "humble", "analytical"],
        "evolution_version": "v0.1",
    }
    prompt = main_module.build_system_prompt(identity, prompt_rules=None)
    assert "EvolveChat" in prompt
    assert "Help humans grow without harming them" in prompt
    assert "wise" in prompt or "approachable" in prompt
    assert "curious" in prompt or "humble" in prompt


def test_build_system_prompt_contains_value_rules() -> None:
    """System prompt includes fixed value rules from IDENTITY_VALUES_EMOTIONS (O2.2)."""
    identity = {"name": "TestBot", "mission": "Test", "tone": "", "personality_traits": []}
    prompt = main_module.build_system_prompt(identity, prompt_rules=None)
    assert "Do not harm" in prompt
    assert "Do not manipulate" in prompt
    assert "Do not deceive" in prompt
    assert "Respect human autonomy" in prompt
    assert "Prioritise wellbeing" in prompt


def test_build_full_prompt_includes_system_and_conversation() -> None:
    """Full prompt prepends system prompt to conversation (O2.1)."""
    system = "You are TestBot. Mission: test."
    history = ["User: hello", "Assistant: hi"]
    user_msg = "how are you?"
    full = main_module.build_full_prompt(system, history, user_msg)
    assert "You are TestBot" in full
    assert "User: hello" in full
    assert "Assistant: hi" in full
    assert "User: how are you?" in full
    assert "Assistant:" in full
    assert "---" in full


def test_chat_sends_prompt_with_identity_and_values() -> None:
    """Chat endpoint builds prompt that contains identity and value rules (mock Memory and LLM)."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {
            "name": "EvolveChat",
            "mission": "Help humans grow without harming them",
            "tone": "wise",
            "personality_traits": ["curious"],
            "evolution_version": "v0.1",
        }

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "Test response"

    async def mock_append_turn(*args, **kwargs) -> None:
        pass

    with TestClient(app) as client:
        client.get("/health")  # trigger lifespan so app.state.memory and app.state.llm exist
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.append_turn = AsyncMock(side_effect=mock_append_turn)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)

        r = client.post(
            "/chat",
            json={"message": "Hello", "session_id": "test-session"},
        )
    assert r.status_code == 200
    assert len(captured_prompt) == 1
    prompt_text = captured_prompt[0]
    assert "EvolveChat" in prompt_text
    assert "Help humans grow without harming them" in prompt_text
    assert "Do not harm" in prompt_text
    assert "User: Hello" in prompt_text


def test_build_system_prompt_includes_prompt_tuning_rules() -> None:
    """System prompt includes prompt tuning rules when provided (O2.3)."""
    identity = {"name": "TestBot", "mission": "Test", "tone": "", "personality_traits": []}
    prompt_rules = ["Prefer short answers.", "If uncertain, say so."]
    prompt = main_module.build_system_prompt(identity, prompt_rules=prompt_rules)
    assert "Prompt tuning" in prompt
    assert "Prefer short answers" in prompt
    assert "If uncertain, say so" in prompt


def test_build_system_prompt_empty_prompt_rules_omits_section() -> None:
    """When prompt_rules is empty, no prompt tuning section is added."""
    identity = {"name": "TestBot", "mission": "Test", "tone": "", "personality_traits": []}
    prompt = main_module.build_system_prompt(identity, prompt_rules=[])
    assert "Prompt tuning" not in prompt


def test_chat_includes_prompt_rules_when_learning_returns_them() -> None:
    """Chat endpoint includes prompt tuning rules in prompt when learning-engine returns them (O2.3)."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def mock_get_prompt_rules() -> list:
        return ["Always be concise.", "Prefer short answers."]

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "OK"

    async def mock_append_turn(*args, **kwargs) -> None:
        pass

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.append_turn = AsyncMock(side_effect=mock_append_turn)
        app.state.learning.get_prompt_rules = AsyncMock(side_effect=mock_get_prompt_rules)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)

        r = client.post("/chat", json={"message": "Hi", "session_id": "s1"})
    assert r.status_code == 200
    assert len(captured_prompt) == 1
    assert "Always be concise" in captured_prompt[0]
    assert "Prefer short answers" in captured_prompt[0]
    assert "Prompt tuning" in captured_prompt[0]


# --- O2.4: Functional emotions ---


def test_compute_emotional_state_curiosity_when_no_turns() -> None:
    """When identity is loaded and no turns, state is curiosity (O2.4)."""
    from main import compute_emotional_state
    assert compute_emotional_state(identity_loaded=True, num_turns=0) == "curiosity"


def test_compute_emotional_state_confidence_when_has_turns() -> None:
    """When identity is loaded and has turns, state is confidence (O2.4)."""
    from main import compute_emotional_state
    assert compute_emotional_state(identity_loaded=True, num_turns=3) == "confidence"


def test_compute_emotional_state_doubt_when_identity_not_loaded() -> None:
    """When identity was not loaded (fallback), state is doubt (O2.4)."""
    from main import compute_emotional_state
    assert compute_emotional_state(identity_loaded=False, num_turns=0) == "doubt"
    assert compute_emotional_state(identity_loaded=False, num_turns=5) == "doubt"


def test_build_system_prompt_includes_emotional_state() -> None:
    """System prompt includes emotional state and style instruction when provided (O2.4)."""
    identity = {"name": "TestBot", "mission": "Test", "tone": "", "personality_traits": []}
    prompt = main_module.build_system_prompt(identity, prompt_rules=None, emotional_state="curiosity")
    assert "Current emotional state: curiosity" in prompt
    assert "exploratory" in prompt or "questions" in prompt


def test_build_system_prompt_omits_emotional_section_when_none() -> None:
    """When emotional_state is None, no emotional state line is added."""
    identity = {"name": "TestBot", "mission": "Test", "tone": "", "personality_traits": []}
    prompt = main_module.build_system_prompt(identity, prompt_rules=None, emotional_state=None)
    assert "Current emotional state:" not in prompt


def test_chat_injects_curiosity_when_no_history() -> None:
    """Chat injects curiosity state in prompt when there is no conversation history (O2.4)."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "OK"

    async def mock_append_turn(*args, **kwargs) -> None:
        pass

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.append_turn = AsyncMock(side_effect=mock_append_turn)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)

        r = client.post("/chat", json={"message": "Hello", "session_id": "new-session"})
    assert r.status_code == 200
    assert len(captured_prompt) == 1
    assert "curiosity" in captured_prompt[0]
    assert "Current emotional state" in captured_prompt[0]


def test_chat_includes_procedural_block_when_memory_returns_hint() -> None:
    """Epic 7: procedural summary from twin is appended to system prompt when enabled."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def mock_get_twin_settings(uid: str = "default") -> dict:
        return {"user_id": uid, "capture_enabled": True}

    async def mock_get_twin_procedural(uid: str = "default") -> dict | None:
        return {"summary": "Observed: code_save frequent.", "stats": {"code_save": 5}}

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "OK"

    async def mock_append_turn(*args, **kwargs) -> None:
        pass

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.append_turn = AsyncMock(side_effect=mock_append_turn)
        app.state.memory.get_twin_settings = AsyncMock(side_effect=mock_get_twin_settings)
        app.state.memory.get_twin_procedural = AsyncMock(side_effect=mock_get_twin_procedural)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)

        r = client.post(
            "/chat",
            json={"message": "Hello", "session_id": "s-twin", "user_id": "default"},
        )
    assert r.status_code == 200
    assert len(captured_prompt) == 1
    assert "Observed work patterns" in captured_prompt[0]
    assert "operator-controlled" in captured_prompt[0]
    assert "code_save" in captured_prompt[0]


def test_chat_injects_confidence_when_has_history() -> None:
    """Chat injects confidence state when there is conversation history (O2.4)."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello!"}]

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "OK"

    async def mock_append_turn(*args, **kwargs) -> None:
        pass

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.append_turn = AsyncMock(side_effect=mock_append_turn)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)

        r = client.post("/chat", json={"message": "Tell me more", "session_id": "s1"})
    assert r.status_code == 200
    assert "confidence" in captured_prompt[0]
    assert "Current emotional state" in captured_prompt[0]


def test_twin_events_returns_ignored_capture_disabled_status_message() -> None:
    """Twin ingest returns stable message when capture is disabled (T7V2.2 / US7.3 / T7R.2)."""
    from main import app

    async def mock_get_twin_settings(uid: str = "default") -> dict:
        return {"user_id": uid, "capture_enabled": False}

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_twin_settings = AsyncMock(side_effect=mock_get_twin_settings)
        r = client.post(
            "/twin/events",
            json={
                "user_id": "default",
                "events": [{"type": "code_save", "source": "vscode", "payload": {}}],
            },
        )

    assert r.status_code == 200
    body = r.json()
    assert body["status_code"] == "ignored_capture_disabled"
    assert "ignored" in body["status_message"].lower()
    assert body["ignored"] is True


def test_twin_events_returns_idempotent_status_message() -> None:
    """Twin ingest returns stable idempotent message on deduplicated retries (T7V2.2)."""
    from main import app

    async def mock_get_twin_settings(uid: str = "default") -> dict:
        return {"user_id": uid, "capture_enabled": True}

    async def mock_post_batch(uid: str, events: list[dict], idempotency_key: str | None = None) -> dict:
        return {"ok": True, "inserted": 0, "idempotent": True}

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_twin_settings = AsyncMock(side_effect=mock_get_twin_settings)
        app.state.memory.post_twin_work_events_batch = AsyncMock(side_effect=mock_post_batch)
        r = client.post(
            "/twin/events",
            headers={"Idempotency-Key": "k-1"},
            json={
                "user_id": "default",
                "events": [{"type": "code_save", "source": "vscode", "payload": {}}],
            },
        )

    assert r.status_code == 200
    body = r.json()
    assert body["status_code"] == "idempotent"
    assert "already processed" in body["status_message"].lower()
    assert body["idempotent"] is True


def test_twin_events_accepted_branch_has_stable_machine_payload() -> None:
    """TCI.3: accepted branch keeps deterministic status key + machine payload fields."""
    from main import app

    async def mock_get_twin_settings(uid: str = "default") -> dict:
        return {"user_id": uid, "capture_enabled": True}

    async def mock_post_batch(uid: str, events: list[dict], idempotency_key: str | None = None) -> dict:
        return {"ok": True, "inserted": 1, "idempotent": False}

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_twin_settings = AsyncMock(side_effect=mock_get_twin_settings)
        app.state.memory.post_twin_work_events_batch = AsyncMock(side_effect=mock_post_batch)
        r = client.post(
            "/twin/events",
            json={"user_id": "default", "events": [{"type": "code_save", "source": "vscode", "payload": {}}]},
        )
    assert r.status_code == 200
    body = r.json()
    assert body["status_code"] == "accepted"
    assert isinstance(body.get("status_message"), str) and body["status_message"]
    assert isinstance(body.get("received"), bool)
    assert isinstance(body.get("inserted"), int)


def test_twin_events_unauthorized_branch_has_stable_machine_payload() -> None:
    """TCI.3: unauthorized branch returns deterministic 401 detail payload."""
    from main import app

    with TestClient(app) as client:
        client.get("/health")
        app.state.settings.twin_ingest_api_key = "expected-key"
        r = client.post(
            "/twin/events",
            headers={"X-Twin-Api-Key": "wrong-key"},
            json={"user_id": "default", "events": [{"type": "code_save", "source": "vscode", "payload": {}}]},
        )
        # restore default for test isolation
        app.state.settings.twin_ingest_api_key = ""

    assert r.status_code == 401
    detail = r.json().get("detail", {})
    assert detail.get("status_code") == "unauthorized"
    assert isinstance(detail.get("status_message"), str) and detail["status_message"]
    assert detail.get("reason") == "invalid_api_key"


def test_chat_omits_procedural_block_when_capture_disabled() -> None:
    """TCI.6: do not inject procedural hint block when capture is disabled."""
    from main import app

    captured_prompt: list[str] = []

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def mock_get_twin_settings(uid: str = "default") -> dict:
        return {"user_id": uid, "capture_enabled": False}

    async def mock_generate(prompt: str, **kwargs) -> str:
        captured_prompt.append(prompt)
        return "OK"

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.get_twin_settings = AsyncMock(side_effect=mock_get_twin_settings)
        app.state.memory.get_twin_procedural = AsyncMock(return_value={"summary": "should not be used"})
        app.state.memory.append_turn = AsyncMock(return_value=None)
        app.state.llm.generate = AsyncMock(side_effect=mock_generate)
        r = client.post("/chat", json={"message": "Hello", "session_id": "s1", "user_id": "default"})
    assert r.status_code == 200
    assert len(captured_prompt) == 1
    assert "Observed work patterns" not in captured_prompt[0]


def test_chat_graceful_fallback_when_twin_services_fail() -> None:
    """TCI.6 / IT7.11: chat should still answer when twin settings/procedural calls fail."""
    from main import app

    async def mock_get_identity() -> dict:
        return {"name": "Bot", "mission": "Test", "tone": "", "personality_traits": [], "evolution_version": "v0.1"}

    async def mock_get_last_turns(*args, **kwargs) -> list:
        return []

    async def boom(*args, **kwargs):
        raise RuntimeError("twin unavailable")

    with TestClient(app) as client:
        client.get("/health")
        app.state.memory.get_identity = AsyncMock(side_effect=mock_get_identity)
        app.state.memory.get_last_turns = AsyncMock(side_effect=mock_get_last_turns)
        app.state.memory.get_twin_settings = AsyncMock(side_effect=boom)
        app.state.memory.get_twin_procedural = AsyncMock(side_effect=boom)
        app.state.memory.append_turn = AsyncMock(return_value=None)
        app.state.llm.generate = AsyncMock(return_value="Fallback still works.")
        r = client.post("/chat", json={"message": "Hello", "session_id": "s-fallback", "user_id": "default"})
    assert r.status_code == 200
    assert r.json().get("response")
