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
