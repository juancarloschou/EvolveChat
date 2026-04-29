# EvolveChat — Technical Backlog (PMV)

Epics, User Stories, dependencies, and weekly deliverables. The cognitive core (identity, values, memory, learning, evolution) is aligned with **[BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md)** (neuroscience and psychology); use it for acceptance criteria and vocabulary in Epic 2–4.

---

## Epic 1 — Chat and Initial UX

**Goal:** Functional chat that interacts with users and captures feedback.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US1.1 | As a user, I want to send messages in the chat and receive model responses. | Frontend, API Gateway, LLM Runtime | Week 1: Basic working chat in React, API communication |
| US1.2 | As a user, I want the system to remember my history. | Memory Engine | Week 1–2: Integration with episodic memory (MongoDB) |
| US1.3 | As an admin, I want to see usage and feedback statistics. | Frontend, API Gateway, Memory Engine | Week 2: Feedback and basic metrics dashboard |

---

## Epic 2 — Persistent Memory

**Goal:** Store interactions and knowledge for later learning.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US2.1 | Store full conversation per user. | MongoDB, API Gateway | Week 1: Persistence in MongoDB |
| US2.2 | Index important knowledge and excerpts in vector DB. | Vector Store, LLM Runtime | Week 2: Qdrant/FAISS integrated |
| US2.3 | Store chatbot identity and style. | SQL Server/PostgreSQL | Week 2: Identity and personality table |

---

## Epic 3 — Initial Learning from Errors (LoRA + Prompt Tuning)

**Goal:** Chatbot improves with explicit feedback.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US3.1 | Detect explicit user error signal (👍/👎). | Frontend, Orchestrator | Week 1: Feedback capture and logging |
| US3.2 | Generate training example from error. | Memory Engine, Learning Engine | Week 2: LoRA training example created |
| US3.3 | Update LoRA adapters locally without changing base model. | LLM Runtime, Learning Engine | Week 2: First LoRA training on 8 GB GPU |
| US3.4 | Inject prompt adjustments for immediate correction. | Orchestrator | Week 2: Prompt tuning working |

---

## Epic 4 — Identity, Morals, and Emotions

**Goal:** Coherent personality and functional values.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US4.1 | Define mission, tone, and persistent personality traits. | Memory Engine | Week 1: Initial identity table |
| US4.2 | Apply values and moral filters to responses. | Orchestrator, LLM Runtime | Week 2: Responses filtered by values |
| US4.3 | Simulate functional emotions (confidence, doubt, curiosity). | Learning Engine | Week 2: Basic emotional state integrated |

---

## Epic 5 — Admin Panel / Observability

**Goal:** Monitor cognitive evolution and chatbot errors.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US5.1 | View conversation history per user. | Frontend, Memory Engine | Week 1: Simple history view |
| US5.2 | Review negative feedback and classified errors. | Learning Engine | Week 2: Error dashboard |
| US5.3 | Manage LoRA updates and rollbacks. | LLM Runtime, Learning Engine | Week 2: Minimal control UI |

---

## Epic 6 — Local Deployment / CI-CD

**Goal:** Fast iteration and local GPU testing.

| ID    | User Story | Dependencies | Weekly deliverable |
|-------|------------|--------------|---------------------|
| US6.1 | Containerise all services (Docker). | All modules | Week 1: Docker images ready |
| US6.2 | Configure local CI/CD pipeline (GitHub Actions / Azure DevOps). | Monorepo | Week 1–2: Basic build + test pipeline |
| US6.3 | Deploy local orchestration (Docker Compose / local K8s). | Docker / K8s | Week 2: Functional demo on local GPU |

---

---

## Epic 7 — Personal observation and cognitive twin

**Goal:** Observe operator work signals (IDE, optional future sensors), persist them safely, aggregate **procedural** hints, and inject hints into chat; optional LoRA remains on curated examples (Epic 3), not raw keystrokes.

| ID    | User Story | Dependencies | Deliverable |
|-------|------------|--------------|-------------|
| US7.1 | As the operator, I want work events from my IDE sent to the stack so the system can learn my patterns. | personal-agent, API Gateway, Orchestrator, Memory Engine | `POST /v1/twin/events`, Mongo `work_events`, admin timeline |
| US7.2 | As the operator, I want procedural hints derived from my events and used in chat when I opt in. | Memory Engine, Orchestrator | `procedural_hints`, system prompt block from GET /twin/procedural |
| US7.3 | As the operator, I want explicit consent (capture on/off) and idempotent ingest. | Memory Engine, Frontend admin | `twin_settings`, `Idempotency-Key` / `client_event_id` |
| US7.4 | As a presenter, I want a short demo script: save files → procedural summary → better contextual suggestions. | US7.1–US7.3 | Twin addendum to demo docs |

**Epic 7 execution policy (2-month product scope):**
- Use **`docs/FUNCIONAL_TWIN_IA_CORE.md`** as the authoritative scope/quality source of truth; `FUNCIONAL_TWIN_IA.md` is reference-only (long-form archive).
- Prioritize deterministic ingest outcomes, consent control, procedural chat value, and QA evidence.
- Keep out of this phase: AGI-like objectives, unsupervised global learning from raw activity, and broad multi-user autonomous training.
- Implement concrete Twin IA core tasks from `BACKLOG_DEMO_2_WEEKS` section `3.11` (`TCI.1`–`TCI.10`) for capture allowlist, sanitizer, idempotency, deterministic aggregation, bounded reward scoring, and UX state mapping.

**Architect decision (2026-04-24) — Twin reward scoring (TCI.7):**
- **Ship `twin_reward_v1` only** for the demo window: minimal deterministic score in `[-1, +1]` from outcome + retry proxy (memory-engine), with persisted `reward_formula_id` for audit. Do **not** silently change v1 semantics after events exist.
- **Richer weighted blend** (as in `FUNCIONAL_TWIN_IA_CORE.md` §10.2 example) is **deferred** to a future **`twin_reward_v2`** when the learning-engine path actually consumes separate normalized terms (explicit feedback, efficiency, stability). Until then, v2 is specification-only to avoid over-claiming RL maturity.
- **Versioning rule:** any formula or weight change → **new** `reward_formula_id`; historical rows remain interpretable under their stored id. Document ids in `API_CONTRACTS.md` and `MEMORY_MODEL.md`. **Implementer guidance:** `docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md` §8.

---

## Key Dependencies (Summary)

- **Orchestrator** → LLM Runtime, Memory Engine
- **Learning Engine** → Memory Engine, Orchestrator (feedback)
- **Personal twin** → API Gateway → Orchestrator → Memory Engine (Epic 7); optional **X-Twin-Api-Key** when configured
- **Frontend** → API Gateway → Orchestrator, Memory Engine
- **CI/CD** → All modules containerised; monorepo root

---

## Priority for Demo

1. Week 1: Chat, API Gateway, episodic memory, Docker.
2. Week 2: Feedback capture, initial LoRA, prompt tuning, minimal identity, admin panel, vector DB.

---

## Task-level backlog (by project, for agents)

For a **complete list of tasks per project** (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine, deployment) with acceptance criteria, unit/integration test markers, and integration points for the 2-week demo, see **[BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md)**. Use it to assign work in parallel (one agent per technology) or to run integration and automated tests.
