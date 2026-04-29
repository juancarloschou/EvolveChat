# EvolveChat — Agent Task Breakdown

This document breaks down backlog items into **concrete, automatable tasks** for Cursor agents. Use it when implementing a User Story.

**Brain architecture:** When implementing **Epic 2 (Memory)**, **Epic 4 (Identity, values, emotions)**, or **orchestrator/learning-engine** tasks, align with [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md): identity = self-model (injected every request); values = conscience (fixed rules + post-filter); episodic/semantic/identity/vector memory; learning = rules + optional LoRA; evolution = versioned identity and rules; O2.4 = functional emotions / metacognition (tone and caution).

---

## Epic 1 — Chat and Initial UX

### US1.1 — Basic chat (Week 1)

| Step | Module | Task |
|------|--------|------|
| 1 | frontend | Add chat UI: message list, input, send button; call `POST /chat` with message and session_id; display response. |
| 2 | api-gateway | Add `ChatController` with `POST /chat`; forward to Orchestrator; return response. |
| 3 | orchestrator | Add endpoint or internal flow: receive message + session_id, call LLM (with minimal prompt), return text. |
| 4 | llm-runtime | Expose inference endpoint (Ollama/vLLM/custom) that accepts prompt and returns generated text. |
| 5 | — | Wire env/config: API base URL in frontend, Orchestrator URL in gateway, LLM URL in orchestrator. |

**Acceptance**: User types in browser, gets a model reply. No memory yet.

### US1.2 — System remembers history (Week 1–2)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Implement episodic store: save conversation turn (user message, assistant message) per session_id/user_id in MongoDB. |
| 2 | orchestrator | Before calling LLM, retrieve last N turns for session from Memory; append to prompt context. After reply, save new turn to Memory. |
| 3 | api-gateway | Pass session_id (and user_id if auth exists) through to Orchestrator. |
| 4 | frontend | Send session_id with every chat message (create once per session, persist in state or storage). |

**Acceptance**: New messages see previous turns in the same session; history persisted.

### US1.3 — Admin usage and feedback stats (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Expose or use existing counts: total conversations, messages, feedback counts (positive/negative). |
| 2 | api-gateway | Add admin endpoint (e.g. GET `/admin/stats`) or use existing memory/history with aggregation; protect by role if needed. |
| 3 | frontend | Add simple dashboard page: display usage and feedback statistics from API. |

**Acceptance**: Admin can see basic usage and feedback metrics.

---

## Epic 2 — Persistent Memory

### US2.1 — Store full conversation (Week 1)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Ensure episodic schema supports full conversation (messages array, metadata). Implement save/load by session_id. |
| 2 | orchestrator | On each turn, persist full user message and assistant response; no deletion for PMV. |

**Acceptance**: Every turn stored in MongoDB; retrievable by session.

### US2.2 — Vector index (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Add vector store client (Qdrant/FAISS); index important excerpts (e.g. assistant answers or tagged snippets) with embeddings. |
| 2 | orchestrator | Optionally retrieve similar past content and add to prompt (RAG-style). |
| 3 | llm-runtime | Use same embedding model for consistency (or document which model). |

**Acceptance**: Embeddings stored; orchestrator can query by similarity.

### US2.3 — Identity and style (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Add identity table/schema: name, mission, tone, personality_traits, version. CRUD or at least read current version. |
| 2 | orchestrator | On each request, load current identity and inject into system prompt. |
| 3 | docs | Align with `docs/IDENTITY_VALUES_EMOTIONS.md`. |

**Acceptance**: Bot responses reflect stored identity.

---

## Epic 3 — Learning from Errors

### US3.1 — Capture feedback (Week 1)

| Step | Module | Task |
|------|--------|------|
| 1 | frontend | Add 👍/👎 (or equivalent) per message; on click call `POST /feedback` with session_id, message_id, positive. |
| 2 | api-gateway | Add `POST /feedback`; forward to Orchestrator. |
| 3 | orchestrator | Receive feedback; persist to Learning Engine or Memory (feedback log with session_id, message ref, positive). |

**Acceptance**: Negative/positive feedback stored and available for learning.

### US3.2 — Training example from error (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | learning-engine | From feedback log + conversation: for negative feedback, build (input_context, wrong_output, desired_output or correction). Store as training example. |
| 2 | memory-engine | Learning Engine reads conversations and feedback; no new endpoint required if data already stored. |

**Acceptance**: Each negative feedback yields at least one training example.

### US3.3 — LoRA training (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | learning-engine | Script: load base model (frozen), add LoRA; train on collected examples; save adapter with version; run simple validation. |
| 2 | llm-runtime | Load adapter by version; support listing and rollback to previous version. |
| 3 | deployment | Document GPU requirement (e.g. 8 GB); optional Docker with GPU for training. |

**Acceptance**: New LoRA adapter can be trained and loaded without changing base weights.

### US3.4 — Prompt tuning (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | learning-engine | Store prompt rules (e.g. "avoid X", "prefer Y") from feedback or classification; expose to Orchestrator. |
| 2 | orchestrator | When building prompt, append current prompt-tuning rules to system prompt. |

**Acceptance**: Immediate corrections possible via prompt without weight update.

---

## Epic 4 — Identity, Morals, Emotions

**Brain alignment:** Identity = persistent **self-model** (BRAIN_ARCHITECTURE_SCIENCE §4); values = **conscience** (vmPFC-like constraints); emotions = functional states that modulate style (§5, §7).

### US4.1 — Identity table (Week 1)

Covered under US2.3.

### US4.2 — Values and moral filters (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | orchestrator | Add fixed value rules to system prompt (see `docs/IDENTITY_VALUES_EMOTIONS.md`). Optionally post-filter LLM output for harmful content. |
| 2 | llm-runtime | Optional: lightweight safety filter before returning response. |

**Acceptance**: Responses align with stated values; harmful outputs blocked or rewritten.

### US4.3 — Functional emotions (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | learning-engine or orchestrator | Compute simple emotional state (e.g. confidence, doubt, curiosity) from context (e.g. feedback, certainty score). |
| 2 | orchestrator | Inject state into prompt or adjust response style (e.g. more hedging when "doubt"). |

**Acceptance**: Response style reflects a simple emotional state.

---

## Epic 5 — Admin Panel

### US5.1 — Conversation history (Week 1)

| Step | Module | Task |
|------|--------|------|
| 1 | api-gateway | Expose GET `/memory/history` or `/admin/conversations` with user/session filter. |
| 2 | frontend | Admin page: list conversations or sessions; drill down to message list. |

**Acceptance**: Admin can view past conversations.

### US5.2 — Error dashboard (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | learning-engine | Expose or persist classified errors (e.g. list of negative feedback with error_type). |
| 2 | api-gateway | Admin endpoint for errors/feedback list. |
| 3 | frontend | Dashboard: list negative feedback and classified errors. |

**Acceptance**: Admin can review errors and negative feedback.

### US5.3 — LoRA / rollback control (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | llm-runtime | Expose "current adapter version" and "list versions"; endpoint or config to set active version. |
| 2 | api-gateway | Admin endpoint to get/set active adapter version (optional). |
| 3 | frontend | Minimal UI: show current version; button to rollback to previous (call API). |

**Acceptance**: Admin can see and rollback adapter version.

---

## Epic 6 — Deployment

### US6.1 — Docker images (Week 1)

| Step | Module | Task |
|------|--------|------|
| 1 | Each module | Add Dockerfile (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine). |
| 2 | deployment | Document build order and tags; optional docker-compose to build all. |

**Acceptance**: Every service buildable as an image.

### US6.2 — CI/CD pipeline (Week 1–2)

| Step | Module | Task |
|------|--------|------|
| 1 | deployment | Add pipeline (e.g. GitHub Actions): build and test each module on PR/push. |
| 2 | Each module | Ensure `npm test` / `dotnet test` / `pytest` run and pass. |

**Acceptance**: Push triggers build and tests for all modules.

### US6.3 — Local orchestration (Week 2)

| Step | Module | Task |
|------|--------|------|
| 1 | deployment | docker-compose.yml: MongoDB, SQL (or Postgres), optional Qdrant; api-gateway, orchestrator, llm-runtime, frontend. GPU for llm-runtime if needed. |
| 2 | deployment | README: how to run `docker-compose up` and open frontend. |

**Acceptance**: One command runs full stack locally (with or without GPU).

---

## Epic 7 — Personal cognitive twin

### US7.1 — Work event ingest (Phase A)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | Mongo collections: `work_events`, `twin_settings`, `procedural_hints`, `twin_idempotency`; POST `/twin/work-events/batch`, GET `/admin/work-events`. |
| 2 | orchestrator | POST `/twin/events` (optional API key), forward to Memory; respect `capture_enabled`. |
| 3 | api-gateway | POST `/v1/twin/events` forward JSON body; GET `/v1/admin/work-events`. |
| 4 | personal-agent | VS Code extension: on save, POST batch with `X-Twin-Api-Key` when env set. |

**Acceptance**: Saving a file in VS Code creates visible rows in admin work-events timeline (same `user_id`).

### US7.2 — Procedural hints in chat (Phase B)

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | After batch insert or POST `/twin/procedural/refresh`, recompute `procedural_hints` summary + stats. |
| 2 | orchestrator | On chat, GET `/twin/settings` + `/twin/procedural`; append summary to system prompt when enabled. |
| 3 | api-gateway | POST `/chat` accepts optional `user_id` for operator scope. |

**Acceptance**: After enough events, chat system prompt includes “Observed work patterns…” block (admin can verify).

### US7.3 — Consent and privacy UI

| Step | Module | Task |
|------|--------|------|
| 1 | memory-engine | GET/PUT `/twin/settings` for `capture_enabled`. |
| 2 | api-gateway | GET/PUT `/v1/admin/twin-settings` proxy to Memory. |
| 3 | frontend | Admin: twin capture toggle + load/save settings. |

**Acceptance**: Disabling capture stops new ingest (`ignored` response) and is visible after refresh.

### US7.4 — Demo script

| Step | Module | Task |
|------|--------|------|
| 1 | docs | Twin addendum: generate events → refresh procedural → ask chat → observe hint block. |

---

## How Agents Should Use This

1. **User says**: "Implement US1.1" (or "basic chat").
2. **Agent**: Opens `docs/BACKLOG.md` and `docs/AGENT_TASKS.md`; finds Epic 1 → US1.1.
3. **Agent**: Follows the US1.1 table in order: frontend → api-gateway → orchestrator → llm-runtime; then config.
4. **Agent**: Uses `.cursor/rules` and module `INSTRUCTIONS.md` while editing each folder.
5. **Agent**: Updates `docs/API_CONTRACTS.md` if new endpoints or request shapes are added.

Repeat for any other Story; respect dependencies (e.g. do US2.1 before US1.2 if you want full persistence first).

---

## QA / Documentation Agent — Recurring Tasks

**Role:** Documentation Agent (Agente de Documentación). **Source of truth for task status:** [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1.

**Objectives:** (1) **Documentation and single report** — technical docs, traceability, and ethics aligned with code and IMPLEMENTER_ASSIGNMENTS; maintain [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) as the **single report** for status, estimates, scope, and blockers. (2) **QA** — maintain test strategy ([QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md)), coordinate with JPO and Implementer, propose ethical validation. (3) **Planning** — maintain [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) (§1 Marketing, §2 QA) and [MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md](MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md).

**QA duties (explicit):**
1. **Run tests on basic modules** — per [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §2: frontend (`npm test`), api-gateway (`dotnet test`), orchestrator / memory-engine / learning-engine (`pytest`); optionally `deployment/tests/` when stack is up. Report pass/fail or blockers.
2. **Maintain the single status report** — [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md): update when IMPLEMENTER_ASSIGNMENTS §1 or deliveries change; keep §1, §2, §5, §6 aligned with §1 (no discrepancies e.g. O2.3 vs LE2.2).
3. **Verify quality of what is implemented** — after each delivery (or in periodic review): check acceptance criteria and DoD; ensure docs and status match §1; fix discrepancies and document in DOCUMENTATION_AGENT_SELF_REVIEW if needed.

### Checklist de 7 tareas (recurring)

| # | Task | When |
|---|------|------|
| 1 | **Read IMPLEMENTER_ASSIGNMENTS §1** — confirm Done / Not started; resolve any discrepancy (e.g. O2.3 vs LE2.2: only §1 is truth). | Every run |
| 2 | **Run tests on basic modules** — frontend, api-gateway, orchestrator, memory-engine, learning-engine (QA_AND_TEST_PLAN §2); deployment/tests/ if applicable. Report result or blockers. | Every QA run / after changes |
| 3 | **Update PROJECT_STATUS_REPORT** — §1 Executive Summary, §2 Task Status, §5 Blockers, §6 Next Steps match IMPLEMENTER_ASSIGNMENTS §1. Create/maintain single status report. | When §1 or deliveries change |
| 4 | **Update PLANNING_MARKETING_AND_QA** — §2.1 status table and §2.2 next steps (e.g. LE2.2 ✅, O2.3 ☐; assign O2.3, then IT1.x, IT2.x). | When status or next batch changes |
| 5 | **Update CRONOGRAMA_DEMO, TEAM_TASKS_CURRENT** — reflect current batch and next suggested (O2.3, IT1.1–IT1.3, O2.4, LE2.1). | When status changes |
| 6 | **After any Implementer delivery** — **verify quality** (acceptance criteria, DoD); run [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §6.7: ARCHITECTURE, API_CONTRACTS, GETTING_STARTED, module READMEs, ETHICS_AND_TRACEABILITY, IMPLEMENTER_ASSIGNMENTS; update traceability if new tests. | After delivery |
| 7 | **Use only PROJECT_STATUS_REPORT** for status/estimates/scope/blockers in messages to JPO or coordination. | Always |

**Checklist de autoevaluación:** [DOCUMENTATION_AGENT_SELF_REVIEW.md](DOCUMENTATION_AGENT_SELF_REVIEW.md) — identity, progress, what was fixed, what’s missing, and this 7-task checklist for the next run.
