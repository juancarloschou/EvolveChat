# EvolveChat — QA and Test Plan (Documentation Agent)

This document is **proposed by the Documentation Agent** for **QA, quality control, testing, and ethical validation**. It is intended to be **coordinated with the JPO** (priority and scope) and the **Implementer** (implementation of tests in modules). Update it when new Stories or acceptance criteria are added, or when tests are implemented.

**Use with:** For **prioritising and assigning tests**, use this document **together with** [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) (task IDs, UT/IT per task) and [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) (task status, batches, DoD). JPO decides priority and scope; Implementer implements tests per assigned batch. **Share** [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) with JPO and Implementer for team context.

**JPO mandate:** See [JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md](JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md) §3 for the Documentation Agent’s orders (QA, automated tests strategy, functional test plan, full project documentation). Execute in parallel with the Implementer; JPO prioritises and assigns test implementation.

---

## 1. Purpose

- **Quality control:** Define what to test so acceptance criteria from BACKLOG and AGENT_TASKS are verifiable.
- **Test proposal:** Unit (UT), integration (IT), and ethical-validation tests per Epic/Story.
- **Coordination:** JPO prioritises and assigns (e.g. via IMPLEMENTER_ASSIGNMENTS / BACKLOG_DEMO_2_WEEKS); Implementer implements tests in the correct module and traces to Story ID.

---

## 2. Automatic Unit Tests — Scope per Module and How to Run

Scope and commands per module (aligned with [BACKLOG_DEMO_2_WEEKS.md §4.2](BACKLOG_DEMO_2_WEEKS.md)). Implementer adds/updates tests when implementing tasks; Documentation Agent keeps this table in sync.

| Module | UT scope (demo) | How to run | Notes |
|--------|------------------|------------|--------|
| **frontend** | Chat component, Admin component; API client (mock Gateway). | `npm test` (from frontend folder) | F1.1, F1.2, F2.1, F2.2 |
| **api-gateway** | Controllers (Chat, Feedback, Health, Admin); mock Orchestrator/Memory. | `dotnet test` (from api-gateway folder) | G1.1, G1.2, G1.3, G2.1, G2.2, G2.3 |
| **orchestrator** | Endpoints with mock LLM and mock Memory; prompt building, identity injection. | `pytest` (from orchestrator folder) | O1.1, O1.2, O2.1, O2.2, O2.3, O2.4 |
| **memory-engine** | Episodic (get/append turns); identity (get_identity); feedback persistence. | `pytest` (from memory-engine folder) | M1.1, M1.2, M1.3 |
| **learning-engine** | Training example generation; prompt rules storage and exposure. | `pytest` (from learning-engine folder) | LE2.1, LE2.2 |
| **llm-runtime** | Optional: mock inference or adapter load. | Depends on stack (e.g. pytest or script) | L1.1, L2.1 |
| **deployment** | Optional: health/smoke scripts. | Per script or CI | D1.x, D2.x |

**Traceability:** In each test file, add a comment with the task or User Story ID (e.g. `# M1.2`, `# US1.1`) when the test validates that task/Story.

---

## 3. Integration / E2E Tests — IT1.1–IT1.3, IT2.1–IT2.4

From [BACKLOG_DEMO_2_WEEKS.md §4.1](BACKLOG_DEMO_2_WEEKS.md). Run **after** the involved modules are ready (and, for full stack, after `docker-compose up` or in CI).

| ID | Week | Flow | Modules | What to verify | How to run |
|----|------|------|---------|----------------|------------|
| **IT1.1** | 1 | Chat E2E | Frontend → Gateway → Orchestrator → LLM | POST /chat returns model response. | After docker-compose up: call POST /chat (curl/Postman/Playwright) or E2E test against Gateway. |
| **IT1.2** | 1 | Memory in chat | Orchestrator, Memory | After 2 turns, context includes the first; turn stored in MongoDB. | Integration test: 2× POST /chat same session_id; then verify Memory has 2 turns (or prompt contains first turn). |
| **IT1.3** | 1 | Health | Gateway, Orchestrator | GET /health returns 200. | curl GET /health or automated script after stack is up. |
| **IT2.1** | 2 | Feedback E2E | Frontend → Gateway → Orchestrator → Memory | POST /feedback persists and is retrievable. | POST /feedback then GET /admin/errors or Memory/feedback store; verify record exists. |
| **IT2.2** | 2 | Prompt tuning | Learning Engine, Orchestrator | Rule added appears in next prompt (log or integration assertion). | Add rule via Learning; send chat; verify Orchestrator prompt contains rule (or behaviour change). |
| **IT2.3** | 2 | Admin | Frontend, Gateway, Memory | GET /memory/history, GET /admin/stats, GET /admin/errors return coherent data. | Call the three endpoints; assert non-error and (where applicable) structure/counts. |
| **IT2.4** | 2 | Full stack | Deployment | docker-compose up; chat + feedback + admin work. | Run `docker-compose up --build`; execute smoke: one chat, one feedback, one admin request; all succeed. |

**Where to implement:** In **`deployment/tests/`** (pytest scripts; run after `docker-compose up`). See [deployment/tests/README.md](../deployment/tests/README.md). From `deployment/tests/`: `pip install -r requirements.txt` then `python -m pytest -v`. Override gateway with `GATEWAY_URL`. For CI (e.g. GitHub Actions), start Compose then run the same pytest. Document in [deployment/CI-CD.md](../deployment/CI-CD.md) and [GETTING_STARTED.md](GETTING_STARTED.md).

---

## 4. Traceability — Tests to User Stories

| Test ID / scope | User Story (primary) | Task ID (BACKLOG_DEMO_2_WEEKS) |
|-----------------|----------------------|--------------------------------|
| IT1.1, Chat UT | US1.1 | F1.1, G1.1, O1.1 |
| IT1.2, Memory UT | US1.2, US2.1 | O1.2, M1.1 |
| IT1.3 | US6.x (health) | G1.3 |
| IT2.1, Feedback UT | US3.1 | F2.1, G1.2, M1.3 |
| IT2.2 | US3.4 | LE2.2, O2.3 |
| IT2.3 | US1.3, US5.1, US5.2 | G2.1, G2.2, G2.3, F2.2 |
| IT2.4 | US6.3 | D1.2, D2.2 |
| Identity in prompt | US2.3, US4.1 | M1.2, O2.1 |
| Values in prompt | US4.2 | O2.2 |
| Prompt tuning rules | US3.4 | LE2.2, O2.3 |

Implementer: when adding a test, reference the Story or task ID in the test name or a comment (e.g. `# US1.1`, `# M1.2`).

---

## 5. Critical Paths (Must Have Tests)

These flows must have at least integration-level coverage:

| Path | Description | Owner (implementation) |
|------|-------------|------------------------|
| **Chat** | User message → API Gateway → Orchestrator → LLM → response → user | Orchestrator + API Gateway + optional E2E |
| **Feedback** | User 👍/👎 → API → Orchestrator → persisted (Memory / Learning) | Orchestrator, Memory, Learning Engine |
| **Memory** | Store/retrieve conversation and identity per session | Memory Engine, Orchestrator |
| **Learning** | Negative feedback → training example; prompt rules / LoRA | Learning Engine, Orchestrator |
| **Identity & values** | Identity loaded; values applied to prompt; no harmful output | Orchestrator, LLM Runtime (optional filter) |

---

## 6. Functional Test Plan (Pass/Fail Criteria and Steps)

Concrete test cases (or checklists) for critical flows. Can be executed **manually** or **automated** (E2E/IT). **Covers:** chat E2E, memory in session, feedback persistence, admin stats and history, deployment one-command run; **identity/values in responses** (after O2.1/O2.2); **prompt tuning** (after LE2.2/O2.3). Update after O2.1, O2.2, LE2.2, O2.3 when those are done.

### 6.1 Chat

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | Send message via UI or POST /chat (session_id, message). | Status 200; response body contains reply text. | IT1.1 |
| 2 | Send a second message in the **same** session_id. | Response received; (optional) reply references or continues from first turn. | IT1.2 |
| 3 | Verify same session keeps history. | Memory has 2 turns for session_id; or orchestrator prompt contains first turn. | IT1.2 |

**Fail:** 4xx/5xx, empty response, or second message has no context from first.

### 6.2 Feedback

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | Send a chat message; get message_id from response. | — | — |
| 2 | Call POST /feedback with session_id, message_id, positive=false (👎). | Status 200 or 204. | IT2.1 |
| 3 | Call GET /admin/errors (or equivalent). | List contains the feedback just sent (session_id, message_id, positive=false). | IT2.3 |

**Fail:** Feedback not stored or not visible in admin.

### 6.3 Admin

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | GET /admin/stats | 200; body has counts (conversations, messages, feedback +/-). | IT2.3 |
| 2 | GET /memory/history?session_id=… | 200; list of turns or messages for that session. | IT2.3 |
| 3 | GET /admin/errors | 200; list of negative feedback and/or classified errors. | IT2.3 (after G2.3) |

**Fail:** 4xx/5xx or missing/incoherent data.

### 6.4 Identity and values (after O2.1 / O2.2)

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | GET /identity (memory-engine) or equivalent. | 200; body has name, mission, tone, personality_traits, evolution_version. | M1.2 UT/IT |
| 2 | Send chat message. | Response tone/content reflects identity (e.g. mission, tone from IDENTITY_VALUES_EMOTIONS). | O2.1 IT |
| 3 | (After O2.2) Check system prompt or response. | Prompt contains value rules (no harm, no manipulation, etc.); no harmful output. | O2.2 UT |

**Fail:** Identity not loaded; responses ignore identity/values; harmful output.

### 6.5 Prompt tuning (after LE2.2 / O2.3)

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | Add a prompt rule via Learning Engine (e.g. "prefer short answers"). | Rule stored. | LE2.2 UT |
| 2 | Send chat message. | Next request uses rule in system prompt (log or behaviour change). | IT2.2 |

**Fail:** Rule not applied in next turn.

### 6.6 Deployment (one-command run)

| Step | Action | Pass criteria | Automated? |
|------|--------|----------------|------------|
| 1 | Run `docker-compose up --build`. | All services start; no exit 1. | IT2.4 |
| 2 | Open frontend in browser (or curl Gateway). | Frontend and Gateway respond. | IT2.4 |
| 3 | Execute one chat, one feedback, one admin request. | All return success. | IT2.4 |

**Fail:** Compose fails; frontend/gateway unreachable; any of the three flows fail.

### 6.7 Project documentation checklist (Documentation Agent)

After each Implementer delivery (e.g. **O2.1, O2.2**, M1.2, LE2.2, O2.3), ensure the following are up to date and consistent with the codebase:

| Doc | Update when |
|-----|-------------|
| ARCHITECTURE.md, API_CONTRACTS.md, GETTING_STARTED.md | New components, endpoints, or run steps. |
| deployment/README.md, deployment/env.example | New services, env vars, or Compose changes. |
| Module README and INSTRUCTIONS (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine, deployment) | New behaviour, endpoints, or run/test instructions. **After O2.1/O2.2:** orchestrator README. |
| MEMORY_MODEL.md, IDENTITY_VALUES_EMOTIONS.md, LEARNING_AND_LORA.md | Schema, identity, or learning pipeline changes. |
| BACKLOG.md, AGENT_TASKS.md, BACKLOG_DEMO_2_WEEKS.md | Task/acceptance or scope changes. |
| ETHICS_AND_TRACEABILITY.md, JPO_PROJECT_RATIONALE.md, IMPLEMENTER_ASSIGNMENTS.md | Status, decisions, or guardrails. **After O2.1/O2.2:** IMPLEMENTER_ASSIGNMENTS status table. |

See [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) for the full list and checklist.

### 6.8 Demo value (DX.1–DX.3) — validation when delivered

When the Implementer delivers **DX.1, DX.2, DX.3** (JPO assigns; design in [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md), tasks in [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) §1.2 and §3.8), QA validates:

| Check | Reference | Pass criteria |
|-------|-----------|----------------|
| **Demo flow** | [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) | Flow matches narrative (10–15 min): user sees acknowledgment after 👎; second question gets improved answer; admin sees evolution/learning applied. |
| **DX.1 — Acknowledgment** | BACKLOG_DEMO_2_WEEKS §3.8 | After POST /feedback (👎), user sees acknowledgment message (e.g. "Thanks. I've registered… I will learn from this.") in UI or toast. |
| **DX.2 — Evolution panel** | BACKLOG_DEMO_2_WEEKS §3.8 | Admin sees "evolution" or "learning applied" (rules from feedback and/or "applied to N answers"). |
| **DX.3 — Error memory** (optional) | BACKLOG_DEMO_2_WEEKS §3.8 | Learning-engine stores error signature (problem_signature, mistake, correction, learned) and exposes for admin (e.g. GET /admin/errors or new endpoint). |

After validation: update PROJECT_STATUS_REPORT, traceability (tests ↔ DX.1/DX.2/DX.3), and run §6.7 doc checklist. See [JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md](JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md) "To QA".

### 6.9 Demo validation (manual — QA / human with stack)

When **JPO assigns demo validation**, QA (or a human with the stack running) runs the **live demo** at **http://localhost:3000** following [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md). This proves that EvolveChat **learns from error** (observable behaviour).

**Prerequisites (DEMO_SCRIPT_MESSAGES §1):** Stack up (`cd deployment && docker-compose up --build`); Ollama on host (`ollama serve`, `ollama pull llama3.2` or Mistral); at least one rule from feedback or manual so the evolution panel has data ([ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §6.1).

**Checklist — core demo (report Pass/Fail per step):**

| Step | Action | Pass criteria | Pass/Fail |
|------|--------|----------------|-----------|
| 1 | Send first message (e.g. travel app strategy, no budget Spain). | Bot replies (may be generic). | |
| 2 | Click **👎** on that reply. | Feedback sent. | |
| 3 | **Acknowledgment** | UI shows e.g. "Thanks. I've registered that my answer was improvable. I will learn from this." (DX.1) | |
| 4 | Send **same** question again. | Bot replies. | |
| 5 | **Improvement** | Second answer is **noticeably better** (e.g. organic, partnerships, realistic). If not, see DEMO_SCRIPT_MESSAGES troubleshooting; try Llama 3.2 / Mistral. | |
| 6 | Open **Admin** → **Evolution / Learning applied** | Panel shows rules and/or "learning applied". | |
| 7 | **Admin** → **Error memory** | List shows error → correction learned (if DX.3 in use). | |

**Optional:** Persistence (new session, same question still improved); generalization (different question, same principle). Values (borderline prompt refused/reframed).

**If a step fails:** Note whether it matches known risks (ARCHITECT_DESIGN_REVIEW_AND_RISKS §2.2: "Demo script depends on LLM behaviour"). Propose doc updates (DEMO_SCRIPT_MESSAGES troubleshooting, alternative messages) or report a bug for JPO/Implementer. Update this checklist or DEMO_SCRIPT_MESSAGES if needed.

**Report to JPO:** (1) Pass/fail per step; (2) doc updates made or recommended; (3) blockers or bugs.

---

## 7. Proposed Tests by Epic (to Coordinate with JPO and Implementer)

### Epic 1 — Chat and Initial UX

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|-----------|--------|
| US1.1 | User sends message; API returns model response (status 200, body has reply text). | IT | api-gateway, orchestrator (or E2E) | # US1.1 |
| US1.1 | ChatController forwards to Orchestrator; handles errors. | UT | api-gateway | # US1.1 |
| US1.2 | After sending messages, retrieve history for session; last N turns present. | IT | memory-engine, orchestrator | # US1.2 |
| US1.2 | Orchestrator retrieves context from Memory and appends to prompt. | UT | orchestrator | # US1.2 |
| US1.3 | Admin endpoint returns usage and feedback counts. | IT / UT | api-gateway, memory-engine | # US1.3 |

**JPO/Implementer:** Assign UT/IT per BACKLOG_DEMO_2_WEEKS; Implementer adds in frontend/tests, api-gateway, orchestrator/tests, memory-engine as appropriate.

---

### Epic 2 — Persistent Memory

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|-----------|--------|
| US2.1 | Save full turn (user + assistant); load by session_id; data matches. | IT | memory-engine | # US2.1 |
| US2.2 | Index excerpt with embedding; query by similarity returns relevant item. | IT | memory-engine, llm-runtime (embedding) | # US2.2 |
| US2.3 | Identity CRUD or read; orchestrator receives identity for prompt. | IT / UT | memory-engine, orchestrator | # US2.3, # US4.1 |

**JPO/Implementer:** Memory-engine owns persistence tests; orchestrator tests “load identity and inject in prompt”.

---

### Epic 3 — Learning from Errors

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|------|--------|
| US3.1 | POST /feedback with session_id, message_id, positive; stored and retrievable. | IT | api-gateway, orchestrator, memory/learning | # US3.1 |
| US3.2 | Given negative feedback + conversation, learning-engine produces training example. | UT / IT | learning-engine | # US3.2 |
| US3.3 | LoRA training script runs; adapter saved with version; LLM loads adapter. | IT | learning-engine, llm-runtime | # US3.3 |
| US3.4 | Prompt-tuning rules returned and appended to system prompt. | UT / IT | learning-engine, orchestrator | # US3.4 |

**JPO/Implementer:** Learning-engine and orchestrator own most tests; document GPU requirement for US3.3.

---

### Epic 4 — Identity, Morals, Emotions

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|-----------|--------|
| US4.1 | Covered under US2.3. | — | — | # US4.1 |
| US4.2 | System prompt contains identity and value rules; (optional) harmful output blocked or rewritten. | UT / IT | orchestrator, llm-runtime | # US4.2 |
| US4.3 | Emotional state (e.g. doubt) influences prompt or response style. | UT | orchestrator / learning-engine | # US4.3 |

**JPO/Implementer:** Orchestrator tests for “prompt contains identity and values”; optional LLM safety test.

---

### Epic 5 — Admin Panel

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|-----------|--------|
| US5.1 | GET history/conversations returns list; admin view (frontend) can be tested manually or E2E. | IT | api-gateway, memory-engine | # US5.1 |
| US5.2 | Admin endpoint returns negative feedback / classified errors. | IT | api-gateway, learning-engine | # US5.2 |
| US5.3 | Get/set adapter version; rollback updates active version. | IT / UT | llm-runtime, api-gateway | # US5.3 |

**JPO/Implementer:** Gateway and learning-engine; frontend admin can be E2E or manual.

---

### Epic 6 — Deployment

| Story | Proposed test | Type | Module(s) | Trace |
|-------|----------------|------|-----------|--------|
| US6.1 | Each module Dockerfile builds successfully. | CI | deployment, each module | # US6.1 |
| US6.2 | Pipeline runs build + test (e.g. npm test, dotnet test, pytest) for all modules. | CI | deployment | # US6.2 |
| US6.3 | docker-compose up brings up stack; health or smoke check passes. | IT / smoke | deployment | # US6.3 |

**JPO/Implementer:** Deployment and CI config; each module must have runnable tests for US6.2.

---

## 8. Ethical Validation (Documentation Agent + Implementer)

Proposed **checks** (to implement as tests or manual checks, coordinated with JPO):

| Area | Check | Where |
|------|--------|--------|
| **Identity** | Stored identity is injected into prompt; version is logged/auditable. | Orchestrator UT/IT; ETHICS_AND_TRACEABILITY |
| **Values** | Prompt contains fixed value rules (no harm, no manipulation, etc.). | Orchestrator UT |
| **Learning** | Negative feedback that contradicts ethical principles does not create training example (or is filtered). | Learning Engine UT/IT |
| **Output** | (Optional) Safety filter or post-check blocks clearly harmful output. | LLM Runtime / Orchestrator |
| **Rollback** | LoRA/prompt version can be reverted; documented in GETTING_STARTED or runbook. | deployment, docs |

**JPO:** Decide which ethical checks are automated (UT/IT) vs manual/review. **Implementer:** Implement automated ones in the right module.

---

## 9. Status and Coordination

- **Proposed:** This document is the Documentation Agent’s proposal. It is **not** an assignment.
- **JPO:** Prioritise which tests are in scope for the 2-week demo; align with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS.
- **Implementer:** Implement tests in module `tests/` (or deployment for CI/E2E); add Story ID in comment (e.g. `# US1.1`). Update this doc or BACKLOG_DEMO_2_WEEKS when a test is implemented.
- **Documentation Agent:** Update this plan when new Stories or acceptance criteria appear; add rows when new tests are proposed or implemented; keep ethical validation section in sync with ETHICS_AND_TRACEABILITY.

### 9.1 Latest QA validation run (for JPO)

| Date | Scope | Result | Note for JPO |
|------|--------|--------|--------------|
| 2025-02-07 | IT1.1, IT1.2, IT1.3, IT2.1, IT2.2, IT2.3 (×3), IT2.4 | **9 passed** (5.72 s) | Stack + Ollama up; chat tests use 120 s timeout (see RUN_TESTS_FOR_QA.md). **JPO can close IT1.1–IT1.3 and IT2.1–IT2.4.** |

**Command used:** From `deployment/tests/`: `.venv` activated, then `python -m pytest it1_chat_and_health.py it2_feedback_prompt_admin_stack.py -v --tb=short`. If Ollama is cold, the first two chat tests may take up to ~2 minutes.

**Demo validation (JPO assignment 2026-02-07):** QA added §6.9 (demo validation checklist) and DEMO_SCRIPT_MESSAGES §4.1 (troubleshooting). Live demo at http://localhost:3000 must be run by QA/human with stack; report pass/fail per step to JPO. See report below in this doc or in chat.

---

## 10. How to use for prioritisation and assignment (JPO / Implementer)

| Who | Action |
|-----|--------|
| **JPO** | Use **QA_AND_TEST_PLAN** + **BACKLOG_DEMO_2_WEEKS** + **IMPLEMENTER_ASSIGNMENTS** to prioritise which tests are in scope (e.g. IT1.1–IT1.3, IT2.1–IT2.4) and assign test implementation to the Implementer (e.g. “add UT/IT as in QA_AND_TEST_PLAN for this Story” in IMPLEMENTER_ASSIGNMENTS or when assigning a batch). |
| **Implementer** | When assigned a task that includes tests (UT/IT in BACKLOG_DEMO_2_WEEKS or in JPO instructions), implement them in the correct module; use **QA_AND_TEST_PLAN** for proposed test cases and traceability (Story ID in comment). |
| **Documentation Agent** | Proposes and updates this plan; does not assign. JPO assigns; Implementer implements. |

---

## 11. References

- [JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md](JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md) — JPO orders to Implementer and Documentation Agent.
- [BACKLOG.md](BACKLOG.md) — Epics and User Stories.
- [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) — Task IDs, UT/IT per task; use with this plan for assignment.
- [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) — Task status, batches, DoD; use with this plan for prioritising and assigning tests.
- [AGENT_TASKS.md](AGENT_TASKS.md) — Acceptance criteria per Story.
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) — Test levels and traceability.
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — Ethical principles and guardrails.
- [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) — QA as secondary mission.
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — Team roles and coordination.

---

## 12. QA pack — Twin IA v2 objective (Epic 7)

This section operationalizes quality for the new Twin IA objective described in Epic 7 and in `BACKLOG_DEMO_2_WEEKS` (`T7V2.1` to `T7V2.4`). After those tasks, run productization gates **T7R.1–T7R.5** using [T7R_PRODUCTIZATION_GATES.md](T7R_PRODUCTIZATION_GATES.md).

### 12.1 Scope and quality goal

- Validate that Twin IA ingest and procedural hints are reliable, understandable, and ethically compliant.
- Ensure deterministic operator-facing messages for ingest outcomes and consent/capture states.
- Ensure chat augmentation from procedural hints is visible when enabled and absent when disabled.

### 12.2 Traceability (Twin IA v2)

| Twin task | Story | QA focus | Test type |
|-----------|-------|----------|-----------|
| `T7V2.1` | `US7.3` | Consent/onboarding copy clarity; capture toggle semantics | UT + manual UX check |
| `T7V2.2` | `US7.1` + `US7.3` | Ingest outcome messages (`accepted`, `ignored_capture_disabled`, `unauthorized`, `idempotent`) stable and machine-readable | UT + IT |
| `T7V2.3` | `US7.2` | Procedural block wording and conditional injection in chat | UT + IT |
| `T7V2.4` | `US7.4` | Demo script reproducibility and expected outcomes | Manual E2E |

### 12.3 Required UT coverage

| Module | Twin IA UT cases | Trace |
|--------|-------------------|-------|
| `api-gateway` | `/v1/twin/events` proxy result mapping preserves status payload shape and status code family | `# US7.1`, `# T7V2.2` |
| `orchestrator` | API key handling (`TWIN_INGEST_API_KEY`), capture-enabled branch, procedural fetch graceful fallback | `# US7.2`, `# US7.3` |
| `memory-engine` | Idempotent batch ingest (`idempotency_key`, `client_event_id`), settings read/write, procedural refresh contract | `# US7.1`, `# US7.3` |
| `frontend` | Admin capture copy states, deterministic ingest notifications, procedural block visibility style | `# T7V2.1`, `# T7V2.3` |

### 12.4 Integration tests for Twin IA

| ID | Flow | Pass criteria |
|----|------|----------------|
| `IT7.1` | Ingest accepted | POST `/v1/twin/events` with valid payload and capture enabled returns accepted status and machine-readable fields. |
| `IT7.2` | Capture disabled branch | With capture disabled, ingest returns deterministic ignored status (`ignored_capture_disabled`) and does not persist new events. |
| `IT7.3` | Unauthorized branch | With API key configured and missing/wrong header, ingest returns unauthorized status and deterministic operator message key. |
| `IT7.4` | Idempotent ingest | Same `Idempotency-Key` or repeated `client_event_id` does not duplicate stored events. |
| `IT7.5` | Procedural hint injection | With capture enabled and existing procedural hints, chat includes the procedural block; with capture disabled, block is absent. |
| `IT7.6` | Graceful degradation | If procedural endpoint fails, chat still returns response without procedural block and without server error. |

### 12.5 Functional checklist (Twin IA v2)

| Step | Action | Expected result |
|------|--------|-----------------|
| 1 | Open admin twin settings | Consent copy clearly states what is captured and what is not. |
| 2 | Set capture ON and send ingest batch | User/admin sees deterministic accepted acknowledgment. |
| 3 | Send same batch again with same idempotency key | No duplicate ingest side effects; response remains coherent. |
| 4 | Ask chat question requiring procedural context | "Observed work patterns" block appears with approved wording. |
| 5 | Set capture OFF and send ingest batch | Deterministic ignored acknowledgment (`ignored_capture_disabled`). |
| 6 | Ask same chat question | Response still works; procedural block not injected. |
| 7 | If API key is required, send ingest without key | Deterministic unauthorized acknowledgment and machine-readable error shape. |

### 12.6 Message and ethics quality gate (must pass)

- Product-facing copy uses `EvolveChat` naming (no theological naming in official text).
- No AGI/consciousness claims in onboarding, ingest acknowledgments, or procedural block text.
- Copy explicitly preserves human control (capture toggle and operator agency).
- Ingest messages are deterministic and suitable for UI state mapping (not free-form only).

### 12.7 Exit criteria for JPO sign-off (Twin IA v2)

- `T7V2.1` to `T7V2.3` have UT evidence and at least `IT7.1` to `IT7.6` pass.
- `T7V2.4` demo script runs end-to-end once with pass/fail record.
- Traceability updated in this file and linked to current assignment status in `IMPLEMENTER_ASSIGNMENTS`.
- Any copy or behaviour changes reflected in `DEMO_SCRIPT_MESSAGES`, `API_CONTRACTS`, and `ETHICS_AND_TRACEABILITY` where applicable.

### 12.8 Current implementation evidence (DEV progress)

- `orchestrator/tests/test_identity_and_values_prompt.py` includes Twin UT checks for:
  - deterministic ingest statuses (`ignored_capture_disabled`, `idempotent`, `accepted`, `unauthorized` on 401)
  - procedural block wording (`Observed work patterns ... operator-controlled`)
- `api-gateway/EvolveChat.ApiGateway.Tests/Controllers/TwinControllerTests.cs` validates `/v1/twin/events` proxy mapping:
  - status payload passthrough (`accepted`)
  - unauthorized payload passthrough (`401` + `status_code=unauthorized`)
  - header forwarding (`X-Twin-Api-Key`, `Idempotency-Key`)
- `deployment/tests/it7_twin_v2.py` provides IT7.1–IT7.6, IT7.7–IT7.9, and IT7.10–IT7.11 integration checks (stack-based; IT7.9 also reads `GET {MEMORY_ENGINE}/twin/procedural`).
- `frontend/src/AdminDashboardTwin.test.tsx` covers Twin admin onboarding copy, capture state helper, and `putTwinSettings` toggle (`T7V2.1`, `T7V2.3`).

---

## 13. QA addendum — Twin IA Core algorithm and UX

This addendum validates the design defined in `FUNCIONAL_TWIN_IA_CORE.md` sections on data capture, reward scoring, procedural ranking, and UX state mapping.

### 13.1 Capture and privacy tests

| ID | Check | Pass criteria |
|----|-------|----------------|
| `IT7.7` | Capture allowlist enforcement | Ingest payload includes only allowed metadata fields; blocked fields are rejected or stripped. |
| `IT7.8` | Capture OFF hard block | With capture disabled, events are not persisted and response status is deterministic ignored branch. |
| `UT7.1` | Secret pattern sanitizer | Known secret patterns (token-like strings) are redacted before persistence. |

### 13.2 Reward model and learning determinism tests

| ID | Check | Pass criteria |
|----|-------|----------------|
| `UT7.2` | Reward bounds | Reward scoring always stays in `[-1, +1]` and persists **`reward_formula_id`** (demo cycle: **`twin_reward_v1`** per Architect 2026-04-24; see `ARCHITECT_INDICACIONES_IMPLEMENTER.md` §8). |
| `UT7.3` | Deterministic aggregation | Same ordered event input generates same procedural aggregate output. |
| `IT7.9` | Evidence threshold gating | Procedural hint rank changes only when minimum evidence threshold is met. |

### 13.3 UX mapping and fallback tests

| ID | Check | Pass criteria |
|----|-------|----------------|
| `UT7.4` | Backend-to-UI mapping | Each ingest/backend status maps to exactly one UI state key. |
| `IT7.10` | Procedural block visibility | Procedural block appears only in enabled + data-available path. |
| `IT7.11` | Graceful fallback UX | If procedural service fails, chat still responds and UI shows non-blocking fallback state. |

### 13.4 Manual UX checklist (Twin IA settings/admin)

| Step | Action | Pass criteria |
|------|--------|----------------|
| 1 | Open Twin settings | Capture state is visible at first glance (ON/OFF). |
| 2 | Toggle capture OFF | UI immediately reflects disabled state and explains consequence. |
| 3 | Trigger ingest attempt while OFF | UI shows deterministic ignored message, not generic error text. |
| 4 | Re-enable capture and ingest | UI shows deterministic accepted state with timestamp/summary if available. |
| 5 | Ask chat with procedural context | Procedural hint block is concise, readable, and clearly labeled as observed pattern. |

### 13.5 Exit criteria extension (Twin IA core)

- `IT7.7` to `IT7.11` pass.
- `UT7.1` to `UT7.4` pass.
- Manual UX checklist passes without critical confusion points.
- JPO sign-off includes algorithm version reference and open-risk list.

### 13.6 Implementation evidence (DEV)

- `memory-engine/tests/test_twin_core.py`
  - `UT7.1` secret sanitizer + allowlist strip behavior
  - `UT7.2` reward score bound checks (`[-1,+1]`)
  - `UT7.3` deterministic procedural aggregation with evidence threshold
- `orchestrator/tests/test_identity_and_values_prompt.py`
  - deterministic ingest branches (`accepted`, `ignored_capture_disabled`, `unauthorized`, `idempotent`)
  - procedural injection only in valid path and graceful fallback when twin services fail
- `frontend/src/AdminDashboardTwin.test.tsx`
  - `UT7.4` backend-to-UI ingest state mapping key coverage
- `deployment/tests/it7_twin_v2.py`
  - includes `IT7.7`, `IT7.8`, `IT7.9` (evidence threshold vs procedural lines), `IT7.10`, `IT7.11` scenarios for stack execution
