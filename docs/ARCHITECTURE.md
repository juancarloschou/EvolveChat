# EvolveChat — Architecture

## 1. External Architecture (System View)

```
[Users]
    ↓
[React Web / Mobile App]  ← frontend
    ↓
[API Gateway (.NET)]      ← api-gateway
    ↓
[Auth & Identity Service]
    ↓
[AI Orchestrator]         ← orchestrator
    ↓
[LLM Runtime (Local GPU / Cloud)]  ← llm-runtime
    ↓
[Memory & Learning]       ← memory-engine + learning-engine
    ↓
[Model Evolution Pipeline]  ← learning-engine + llm-runtime

[Personal agent / IDE extension]  ← personal-agent (optional, Epic 7)
    ↓  POST /v1/twin/events (batched work signals)
[API Gateway] → [Orchestrator] → [Memory Engine]  (work_events + procedural hints)
```

**Auth:** Not required for the demo (no auth or single API key). The Auth & Identity Service in the diagram is for future production.

## 2. Internal Architecture (Cognitive Core)

The “brain” of the system (Orchestrator + Memory + Learning) is designed along evidence-based cognitive science: **cognition**, **memory** (episodic, semantic, identity, vector), **identity/self**, **values/conscience**, **learning**, **evolution**, and **metacognition**. For the science and glossary, see **[BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md)**.

Inside **Orchestrator** + **Learning Engine**:

```
[Perception]           → Error detection, intent, sentiment, confidence
        ↓
[Belief System]        → Belief store, confidence, contradiction resolution
        ↓
[Memory System]        → Episodic (turns) | Semantic (beliefs) | Identity (self-model) | Vector (RAG) | **Procedural (work patterns, Epic 7)**
        ↓
[Learning Engine]      → Error classification, training examples, prompt rules, optional LoRA
        ↓
[Hypothesis Generator] → Alternatives, ranking
        ↓
[Simulation / Safety]  → Sandbox, safety validation, post-filter
        ↓
[Update Engine]        → Prompt tuning, LoRA, rollback (versioned evolution)
        ↓
[Metacognition]        → Self-monitor, strategy switch, risk assessment
```

**Current PMV** implements a subset: identity, values, prompt rules (from Learning Engine), and post-filter. Perception, Belief System, Metacognition, etc. are **roadmap** (see §8).

## 3. Component Mapping to Repo

| Component              | Repo folder      | Tech |
|------------------------|------------------|------|
| Frontend               | frontend/        | React |
| API Gateway            | api-gateway/     | ASP.NET Core |
| AI Orchestrator        | orchestrator/    | Python FastAPI / .NET Worker |
| LLM Runtime            | llm-runtime/     | PyTorch, Ollama, vLLM |
| Episodic Memory        | memory-engine/   | MongoDB |
| Semantic / Identity    | memory-engine/   | SQL Server / PostgreSQL |
| Vector Store           | memory-engine/   | Qdrant / FAISS |
| Learning / LoRA        | learning-engine/ | Python, PyTorch, PEFT |
| Deployment             | deployment/      | Docker, K8s, Azure |
| Personal twin ingest   | personal-agent/ (VS Code ext + docs) | TypeScript (extension); events → Gateway |
| Work events & procedural hints | memory-engine/ (MongoDB) | `work_events`, `procedural_hints`, `twin_settings` |

## 4. Data Flow (Simplified)

1. **User** → Frontend (chat message + optional feedback).
2. **Frontend** → API Gateway (auth, rate limit).
3. **API Gateway** → Orchestrator (request + user/session id + optional **user_id** for twin context).
4. **Orchestrator** → Memory Engine (retrieve episodic + semantic + **identity at request time** + optional **procedural hint** when twin capture is enabled); build system prompt (identity + fixed values + procedural block) + history + user message.
5. **Orchestrator** → LLM Runtime (prompt + context); LLM returns response; optional **post-filter** on output (blocklist/regex for harmful phrases).
6. **Orchestrator** → Memory Engine (store turn); → Frontend (response).
7. **Feedback** → Orchestrator → Learning Engine (log error, generate example); optionally trigger LoRA/prompt update. For automatic learning from 👎, **LE2.1** (rule/example generation from feedback) must be implemented, or rules can be added manually for the demo.

8. **Personal twin (Epic 7):** Local agent or IDE extension → **POST /v1/twin/events** (Gateway) → Orchestrator (optional **X-Twin-Api-Key** if `TWIN_INGEST_API_KEY` is set) → Memory **POST /twin/work-events/batch** → Mongo `work_events`; **procedural_hints** refreshed from aggregates; chat path loads **GET /twin/procedural** when `capture_enabled` is true and appends a short “observed work patterns” block to the system prompt (graceful skip on failure).

**Implementation note:** Identity is loaded **per request** from Memory Engine (GET /identity) so that identity changes (e.g. DB update) are reflected without redeploy. Post-filter is a lightweight safety layer (e.g. blocklist); see orchestrator README.

### 4.1 Identity and values flow (current implementation)

Explicit sequence for chat request (O2.1, O2.2):

1. Orchestrator receives message + session_id.
2. **GET** Memory Engine **/identity** → { name, mission, tone, personality_traits, evolution_version }.
3. Build **system prompt** = identity (name, mission, tone, traits) + **fixed value rules** (do not harm, do not manipulate, etc.).
4. **GET** Memory Engine last N turns for session_id → conversation history.
5. **Full prompt** = system prompt + separator + history + user message.
6. **POST** LLM Runtime → generated text.
7. **Post-filter** (optional blocklist/regex) on generated text → final response.
8. **POST** Memory Engine append turn (user message, assistant response, message_id).
9. Return response + session_id + message_id to Gateway.

For design principles (scalability, resilience, safety, ethics), see [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md).

### 4.2 Prompt tuning flow (O2.3 — when implemented)

When the Orchestrator loads prompt-tuning rules from the Learning Engine (O2.3):

1. Before building the system prompt, Orchestrator **GET** Learning Engine **/rules** → `{ "rules": ["rule1", "rule2", ...] }`.
2. **System prompt** = identity (from Memory) + fixed value rules + **prompt tuning rules** (from Learning Engine). If Learning Engine is unavailable or returns empty, use an empty list (graceful degradation).
3. Full prompt = system prompt + history + user message; then **POST** LLM Runtime as in §4.1.

Learning Engine (LE2.2) exposes GET /rules; Orchestrator (O2.3) calls it at request time and appends rules to the system prompt. See [API_CONTRACTS.md](API_CONTRACTS.md) “Learning Engine (internal — LE2.2, O2.3)”.

### 4.3 Functional emotions flow (O2.4 — when implemented)

When the Orchestrator injects **functional emotional state** into the system prompt (O2.4):

1. Before building the system prompt, Orchestrator computes an **emotional state** from context: e.g. **curiosity** (no prior turns), **confidence** (identity loaded and conversation has turns), **doubt** (identity fallback / uncertain context), **concern** (as defined in implementation).
2. The state is mapped to a **style instruction** (e.g. “More exploratory; ask questions” for curiosity; “Prefer hedging when uncertain” for doubt) and appended to the system prompt as “Current emotional state: X. Style: …”.
3. Full prompt = identity + fixed values + prompt rules (O2.3) + **emotional state line** (if present) + history + user message; then **POST** LLM Runtime as in §4.1.

This modulates tone and style without changing identity or values. For the science (metacognition, self-regulation, functional emotions), see [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) §7 (Metacognition and Executive Function) and §8 (Refined Internal Architecture).

### 4.4 Admin evolution and error-memory flow (DX.2, DX.3)

For the admin dashboard “Evolution / Learning applied” and “Error memory”:

1. **Frontend** (admin) → **API Gateway** GET /v1/admin/evolution and GET /v1/admin/learning-errors.
2. **API Gateway** → **Learning Engine** GET /evolution → `{ "rules", "rules_count" }`; GET /learning/errors → `{ "errors": [ { problem_signature, mistake, correction, learned, ts }, ... ] }`.
3. Gateway returns data to frontend; admin UI shows rules count, rules list, and error memory (mistake → correction, learned).

Error memory entries are stored by the Learning Engine when the Orchestrator sends a training example (e.g. on 👎) via POST /training-examples (LE2.1, DX.3). See [API_CONTRACTS.md](API_CONTRACTS.md) “Learning Engine (internal — LE2.2, O2.3, LE2.1, DX.3)”.

### 4.5 Demo flow: learning from error (narrative → architecture)

The demo at http://localhost:3000 is designed to show **learning from error** in 10–15 minutes. The following maps the **user-visible narrative** to the **data flow** in this section:

| Demo step | What the user sees | Architecture (this doc) |
|-----------|--------------------|---------------------------|
| 1. First answer (mediocre) | User asks a hard question; bot replies. | §4.1–§4.3: Orchestrator builds prompt (identity + values + **rules** from Learning Engine §4.2) + history + message → LLM → response; turn stored (§4.1 step 8). |
| 2. User clicks 👎 | Feedback sent. | Frontend → Gateway → Orchestrator/Memory (feedback stored); **Learning Engine** receives or is triggered (LE2.1: training example / rule from 👎). |
| 3. Acknowledgment | UI shows “I will learn from this.” | DX.1 (frontend or backend); confirms feedback was accepted and learning pipeline triggered. |
| 4. Same question again | User asks the same question. | **Next request:** Orchestrator **GET /rules** (§4.2) → rules now include the one from step 2 → system prompt = identity + values + **updated rules** → LLM → **improved** answer. |
| 5. Admin evolution panel | Admin sees rules and error memory. | §4.4: Frontend → Gateway GET /admin/evolution, GET /admin/learning-errors → Learning Engine GET /evolution, GET /learning/errors → UI shows rules count, rules list, error memory (mistake → correction). |

**Design prerequisite for the demo:** At least one **rule** must exist so the “better answer” and evolution panel are visible. Either (a) LE2.1 creates a rule from 👎, or (b) rules are added manually (e.g. POST /rules or seed data) before or during the demo. Otherwise the evolution panel is empty and the “ask again → better answer” moment may not show. See [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) and [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md); risks in [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §2.2 and §6.1.

## 5. Resilience and Scalability

- **Stateless**: API Gateway and Orchestrator; scale horizontally.
- **State**: Only in Memory Engine and LLM runtime (model + adapters).
- **Failure**: Retries with backoff to LLM and Memory; circuit breaker if needed.
- **Graceful degradation**: If Memory is down, chat can proceed without history for that request; if GET /identity fails, Orchestrator uses a default identity; if Learning Engine GET /rules fails or is unavailable, Orchestrator uses an empty list of prompt rules so the user still gets a response. If twin/procedural or twin/settings calls fail, chat proceeds **without** procedural context.
- **Twin ingest idempotency:** Memory Engine accepts optional `idempotency_key` on batched work events and optional `client_event_id` per event to reduce duplicates (extension retries). **Offline buffer (optional):** local agent may use SQLite or Redis Streams before POSTing to Gateway; not required for Phase A.
- **Secrets**: Environment or vault; never in repo.

## 6. Demo simplifications (2-week PMV)

To reach a working demo fast:

| Area | Full design | Demo shortcut |
|------|-------------|----------------|
| **LLM** | vLLM / custom runtime | **Ollama** locally (e.g. `llama3.1` or `mistral`); same OpenAI-compatible API |
| **Auth** | JWT, user identity | Single API key or no auth; add JWT in next iteration |
| **Memory** | Dedicated Memory API service | Orchestrator uses MongoDB + PostgreSQL **directly** (same interface contract) |
| **Vector DB** | Qdrant/FAISS from day one | **Optional** in Week 2; chat works without it |
| **Learning** | Full LoRA pipeline | **Prompt tuning first**; one LoRA run by end of Week 2 is enough for demo |
| **Identity** | Versioned, CRUD UI | Single row in SQL; read by Orchestrator **at request time** (no cache for demo); edit via SQL or minimal admin later |
| **Post-filter** | Full content moderation | Simple blocklist/regex in Orchestrator on LLM output; extend as needed |

These choices keep the architecture valid and allow upgrading each piece later without rewrites.

---

## 7. Demo value: demonstrating learning from error

The demo is designed to show **observable learning** from human feedback in 10–15 minutes. See **[DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md)** for the full flow (four layers: user-visible, backend, cognitive, proof), the presenter script, and what the demo does and does not claim.

**Summary:**

- **User:** Asks a hard question → gets a mediocre answer → clicks 👎 (optional comment) → sees **acknowledgment** (“I will learn from this”) → asks again → sees **improved** answer.
- **Backend:** Feedback → Learning Engine (error classification, rule or example) → rules stored → next request loads rules into prompt → behaviour improves.
- **Proof:** Persistence (new session, same question still improved), generalization (different question, same principles), admin panel (errors + evolution / learning applied).
- **Honest scope:** No real-time model retraining, no base-weight changes during demo, no AGI claim. Learning = **structured, cumulative** (prompt rules + optional LoRA offline).

Tasks that close the gap between current implementation and this demo narrative (e.g. acknowledgment message, evolution panel) are in [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) under “Demo value (demonstrar aprendizaje)”.

---

## 8. Post-PMV vision (for later, not in current scope)

To align with a **future** design where the orchestrator is a **decision engine** (not just a prompt builder) and memory has **explicit intent**:

- **Orchestrator:** Could evolve to hold explicit **TaskState** (goal, subgoals, agents_used, confidence, cost, errors) and decide **which agents** to call and in what order (Reasoner, Planner, Critic, Tool agents, Domain agents). Current PMV: single orchestrator, single LLM call, identity + values + rules in prompt.
- **Memory:** Already split into episodic (turns), identity (self-model), and optional vector. A **belief store** (semantic memory: facts, domain rules, confidence) and **error memory** (problem_signature, mistake, correction) can be added later for richer “belief updated” and “learning applied” visibility.
- **Agents:** Current PMV is one orchestrator + one LLM. A future step could introduce **specialized agents** (thinking vs action vs domain) coordinated by the orchestrator. Not required for the 2-week demo.

This vision is **not** implemented in the current backlog; it is documented here so the architecture can evolve without breaking the demo-first approach.

---

## 9. Epic 7 — Personal cognitive twin (observation path)

**Goal:** Capture **structured work signals** (IDE save, branch metadata, etc.) for a **single operator**, aggregate **procedural hints** (how work tends to be done), and inject hints into chat **without** changing base model weights.

| Piece | Responsibility |
|-------|----------------|
| **personal-agent** | VS Code/Cursor extension (or future .NET daemon) emits JSON batches to `POST /v1/twin/events`. |
| **API Gateway** | Proxies twin ingest to Orchestrator; exposes admin **GET /v1/admin/work-events**, **GET/PUT /v1/admin/twin-settings** to Memory Engine. |
| **Orchestrator** | Optional API key check (`TWIN_INGEST_API_KEY` / `X-Twin-Api-Key`); respects **capture_enabled**; forwards batches to Memory; on **POST /chat** loads procedural summary when enabled. |
| **Memory Engine** | Persists `work_events`, `twin_settings`, `procedural_hints`, `twin_idempotency`; **POST /twin/procedural/refresh** recomputes aggregates. |

**Privacy:** `capture_enabled` defaults true for local demo; operator disables capture via admin UI → ingest returns `ignored: true` with `status_code: ignored_capture_disabled`. Do not send secrets or full file contents in payloads; extension sends paths and metadata only.

**Non-goals (Phase A–B):** multi-machine sync, browser full-page capture, unsupervised LoRA from raw events (use curated training pipeline — Epic 3 / LE2.3).

---

For diagrams (UML, C4), see `docs/diagrams/` when added.
