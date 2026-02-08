# Orchestrator — EvolveChat

Coordinates chat flow: prompt building, memory retrieval, LLM calls, feedback handling, and prompt tuning.

## Role

- **Prompt builder:** Compose system prompt (identity, values, rules) + retrieved memory + user message.
- **Memory retriever:** Call Memory Engine for episodic (conversation), semantic, identity, and optional vector search.
- **LLM caller:** Send prompt to LLM Runtime; get response; optionally stream.
- **Error/feedback:** Receive feedback from API Gateway; log to Learning Engine; trigger prompt tuning.
- **Values/emotions:** Apply moral filters and emotional state in prompt or post-processing.

## Stack

- **Python 3.10+** with **FastAPI** (or .NET Worker if preferred)
- **HTTP client:** httpx or aiohttp to LLM and Memory
- **Config:** pydantic-settings or env

## Structure (to be created)

```
orchestrator/
├── services/       # prompt_builder, memory_client, llm_client, feedback_handler
├── utils/          # helpers, config
├── main.py         # FastAPI app
├── tests/
├── requirements.txt
├── Dockerfile
└── README.md (this file)
```

## Backlog

- **Epic 1:** Chat + memory context (US1.1, US1.2)
- **Epic 2:** Use Memory Engine for store/retrieve (US2.x)
- **Epic 3:** US3.1 (feedback), US3.4 (prompt tuning)
- **Epic 4:** US4.2 (values), US4.3 (emotions)

## Commands (placeholder)

```bash
pip install -r requirements.txt
uvicorn main:app --reload
pytest
```

## Config

- **LLM_BASE_URL** — LLM Runtime (e.g. `http://llm-runtime:8080`).
- **MEMORY_ENGINE_URL** — Memory Engine (e.g. `http://memory-engine:5001`); used for turns and **GET /identity** (O2.1).
- **LEARNING_ENGINE_URL** — Learning Engine (e.g. `http://learning-engine:5002`); used for **GET /rules** (O2.3). If empty or unreachable, prompt tuning rules are omitted (graceful degradation).
- **MEMORY_TURNS_CONTEXT** — Number of last turns to include in context (default 10).

## Implementation (O2.1, O2.2, O2.3, O2.4)

- **O2.1:** On each chat request, the orchestrator loads the current bot identity from Memory Engine (**GET {MEMORY_ENGINE_URL}/identity**) and injects it into a **system prompt** (name, mission, tone, personality_traits). The full prompt sent to the LLM is: system prompt + separator + conversation history + user message.
- **O2.2:** Fixed value rules from [IDENTITY_VALUES_EMOTIONS.md](../docs/IDENTITY_VALUES_EMOTIONS.md) (do not harm, do not manipulate, do not deceive, respect human autonomy, prioritise wellbeing) are appended to the system prompt. Optional light post-filter on LLM output is in place (extensible for safety).
- **O2.3:** The orchestrator calls Learning Engine **GET {LEARNING_ENGINE_URL}/rules** and appends the returned rules to the system prompt under a "Prompt tuning (apply in your responses)" section. If LEARNING_ENGINE_URL is not set or the request fails, the list of rules is empty (no failure of the chat request).
- **O2.4 (Functional emotions):** A simple **emotional state** (confidence, doubt, curiosity, concern) is computed from context and injected into the system prompt so the LLM modulates tone. States: **curiosity** when the conversation has no prior turns; **confidence** when identity is loaded and there is history; **doubt** when identity could not be loaded (fallback). The prompt includes a "Current emotional state: X. Style: …" line so response style reflects the state (e.g. more exploratory for curiosity, more hedging for doubt). Aligned with [IDENTITY_VALUES_EMOTIONS.md](../docs/IDENTITY_VALUES_EMOTIONS.md) and [BRAIN_ARCHITECTURE_SCIENCE.md](../docs/BRAIN_ARCHITECTURE_SCIENCE.md).

## Docs

- [Architecture](../docs/ARCHITECTURE.md)
- [Memory model](../docs/MEMORY_MODEL.md)
- [Identity, values, emotions](../docs/IDENTITY_VALUES_EMOTIONS.md)
