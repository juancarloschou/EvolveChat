"""
Orchestrator — Prompt building, memory retrieval, LLM call, store turn, feedback (US1.1–US1.2, US3.1).
O2.1: Load identity from memory-engine, inject into system prompt.
O2.2: Add fixed value rules (IDENTITY_VALUES_EMOTIONS) to system prompt.
O2.3: Load prompt tuning rules from learning-engine, append to system prompt.
O2.4: Functional emotions — simple state (confidence, doubt, curiosity, concern) modulates tone in prompt.
"""
from __future__ import annotations

import uuid
from typing import Literal
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings

from services.learning_client import LearningClient
from services.llm_client import LLMClient
from services.memory_client import MemoryClient

# Fixed value rules for system prompt (O2.2 — from docs/IDENTITY_VALUES_EMOTIONS.md)
FIXED_VALUE_RULES = """
- Do not harm.
- Do not manipulate.
- Do not deceive.
- Respect human autonomy.
- Prioritise wellbeing.
- Never claim certainty when uncertain.
""".strip()

# O2.4 — Functional emotional states (IDENTITY_VALUES_EMOTIONS, BRAIN_ARCHITECTURE_SCIENCE)
EmotionalState = Literal["confidence", "doubt", "curiosity", "concern"]

EMOTIONAL_STATE_STYLE: dict[EmotionalState, str] = {
    "confidence": "More direct, less hedging. You can state conclusions clearly when appropriate.",
    "doubt": "Prefer hedging and asking for clarification when the question is ambiguous or uncertain.",
    "curiosity": "More exploratory; ask questions and show interest in the user's perspective.",
    "concern": "Be cautious; if ethical or safety implications arise, suggest human review or qualify your answer.",
}


def compute_emotional_state(
    identity_loaded: bool,
    num_turns: int,
) -> EmotionalState:
    """
    Compute a simple functional emotional state from context (O2.4).
    Used to modulate tone in the system prompt; not real feelings.
    """
    if not identity_loaded:
        return "doubt"  # Uncertain about context (e.g. identity fallback)
    if num_turns == 0:
        return "curiosity"  # New conversation
    return "confidence"  # Ongoing conversation with identity

# Default identity when memory-engine /identity is unavailable (graceful degradation)
DEFAULT_IDENTITY = {
    "name": "EvolveChat",
    "mission": "Help humans grow without harming them",
    "tone": "wise, approachable, honest",
    "personality_traits": ["curious", "humble", "analytical"],
    "evolution_version": "v0.1",
}


class Settings(BaseSettings):
    llm_base_url: str = Field(default="http://localhost:8080", alias="LLM_BASE_URL")
    memory_engine_url: str = Field(default="http://localhost:5001", alias="MEMORY_ENGINE_URL")
    learning_engine_url: str = Field(default="", alias="LEARNING_ENGINE_URL")
    request_timeout_seconds: float = Field(default=120.0, alias="ORCHESTRATOR_LLM_TIMEOUT")
    memory_turns_context: int = Field(default=10, alias="MEMORY_TURNS_CONTEXT")

    class Config:
        env_file = ".env"
        extra = "ignore"


class ChatRequest(BaseModel):
    message: str
    session_id: str


class ChatResponse(BaseModel):
    response: str
    session_id: str
    message_id: str | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    s = Settings()
    app.state.settings = s
    app.state.llm = LLMClient(base_url=s.llm_base_url, timeout=s.request_timeout_seconds)
    app.state.memory = MemoryClient(base_url=s.memory_engine_url)
    app.state.learning = LearningClient(base_url=s.learning_engine_url)
    yield
    await app.state.llm.aclose()
    await app.state.memory.aclose()
    await app.state.learning.aclose()


app = FastAPI(title="EvolveChat Orchestrator", version="0.1.0", lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/chat", response_model=ChatResponse)
async def chat(body: ChatRequest):
    """
    Retrieve last N turns from Memory, build prompt with context, call LLM, save new turn to Memory.
    """
    if not (body.message or "").strip():
        raise HTTPException(status_code=400, detail="message is required")
    session_id = body.session_id or "default"
    llm: LLMClient = app.state.llm
    memory: MemoryClient = app.state.memory
    settings: Settings = app.state.settings
    n_turns = settings.memory_turns_context

    # Retrieve last N turns for context
    history_lines: list[str] = []
    try:
        turns = await memory.get_last_turns(session_id, n_turns)
        for t in turns:
            role = t.get("role", "user")
            content = (t.get("content") or "").strip()
            if content:
                history_lines.append(f"{role.capitalize()}: {_sanitise(content)}")
    except Exception:
        turns = []

    # O2.1: Load identity from memory-engine; inject into system prompt
    identity = DEFAULT_IDENTITY
    identity_loaded = False
    try:
        identity = await memory.get_identity()
        identity_loaded = True
    except Exception:
        pass

    # O2.3: Load prompt tuning rules from learning-engine (graceful: empty if unavailable)
    prompt_rules: list[str] = []
    try:
        prompt_rules = await app.state.learning.get_prompt_rules()
    except Exception:
        pass

    # O2.4: Functional emotional state from context; modulates tone in prompt
    num_turns = len(turns) if turns else 0
    emotional_state = compute_emotional_state(identity_loaded=identity_loaded, num_turns=num_turns)
    system_prompt = build_system_prompt(
        identity, prompt_rules=prompt_rules, emotional_state=emotional_state
    )
    prompt = build_full_prompt(system_prompt, history_lines, body.message)

    try:
        text = await llm.generate(prompt)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {str(e)}")

    response_text = _post_filter((text or "").strip() or "(No response)")
    message_id = f"msg_{uuid.uuid4().hex}"

    # Persist turn to Memory
    try:
        await memory.append_turn(
            session_id=session_id,
            user_message=body.message.strip(),
            assistant_message=response_text,
            message_id=message_id,
        )
    except Exception:
        # Log but do not fail the request
        pass

    return ChatResponse(response=response_text, session_id=session_id, message_id=message_id)


class FeedbackRequest(BaseModel):
    session_id: str
    message_id: str
    positive: bool


@app.post("/feedback")
async def feedback(body: FeedbackRequest):
    """Receive feedback from gateway; persist to Memory (US3.1). On negative, send to Learning Engine (LE2.1)."""
    memory: MemoryClient = app.state.memory
    try:
        await memory.store_feedback(
            session_id=body.session_id,
            message_id=body.message_id,
            positive=body.positive,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Memory error: {str(e)}")

    if not body.positive and app.state.learning._base:
        turns = []
        try:
            turns = await memory.get_last_turns(body.session_id, n=10)
        except Exception:
            pass
        for i, t in enumerate(turns):
            if t.get("role") == "assistant" and t.get("id") == body.message_id and i > 0:
                user_msg = (turns[i - 1].get("content") or "").strip()
                asst_msg = (t.get("content") or "").strip()
                if user_msg or asst_msg:
                    await app.state.learning.post_training_example(
                        input_context=user_msg[:4000],
                        wrong_output=asst_msg[:4000],
                        desired_output="",
                    )
                break

    return {"received": True}


def _sanitise(s: str, max_len: int = 8000) -> str:
    """Avoid injecting user content unsanitised; truncate for safety."""
    s = (s or "").strip()
    s = s.replace("\x00", "")
    if len(s) > max_len:
        s = s[:max_len] + "..."
    return s


def build_system_prompt(
    identity: dict,
    prompt_rules: list[str] | None = None,
    emotional_state: EmotionalState | None = None,
) -> str:
    """Build system prompt from identity (O2.1), values (O2.2), prompt tuning (O2.3), and emotional state (O2.4)."""
    name = identity.get("name", "Assistant")
    mission = identity.get("mission", "")
    tone = identity.get("tone", "")
    traits = identity.get("personality_traits") or []
    traits_str = ", ".join(traits) if isinstance(traits, list) else str(traits)
    lines = [
        f"You are {name}.",
        f"Mission: {mission}." if mission else "",
        f"Tone: {tone}." if tone else "",
        f"Personality traits: {traits_str}." if traits_str else "",
        "",
        "Values (always follow):",
        FIXED_VALUE_RULES,
    ]
    if emotional_state and emotional_state in EMOTIONAL_STATE_STYLE:
        lines.extend([
            "",
            f"Current emotional state: {emotional_state}. Style: {EMOTIONAL_STATE_STYLE[emotional_state]}",
        ])
    if prompt_rules:
        lines.extend(["", "Prompt tuning (apply in your responses):"] + [f"- {r}" for r in prompt_rules if (r or "").strip()])
    return "\n".join(l for l in lines if l is not None and l != "").strip()


def build_full_prompt(system_prompt: str, history_lines: list[str], user_message: str) -> str:
    """Prepend system prompt to conversation (history + user message) for LLM (O2.1)."""
    conversation = "\n".join(history_lines) if history_lines else ""
    if conversation:
        conversation += f"\nUser: {_sanitise(user_message)}\nAssistant:"
    else:
        conversation = f"User: {_sanitise(user_message)}\nAssistant:"
    return f"{system_prompt}\n\n---\n\n{conversation}"


def _post_filter(text: str) -> str:
    """Optional light post-filter on LLM output (O2.2). For PMV, pass-through; extend to block/rewrite harmful content."""
    if not text or not text.strip():
        return text
    # Placeholder: could check for harmful phrases and rewrite or truncate
    return text.strip()
