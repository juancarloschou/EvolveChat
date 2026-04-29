# EvolveChat — Agent Roles and Onboarding

In Cursor you **do not create separate agent instances**. You assign a **role** per conversation by telling the AI what to do and which context to use. This document defines the roles and **exactly what info to give** each one.

---

## 0. Identity & Human Counterpart

- **Human expert / product owner:** **Juan Carlos** — expert in development; can support design, review, and implementation decisions.
- **Expertise available:** React, .NET, Azure, Linux, Python, local LLM, APIs, Node.js, SQL, MongoDB, and related stack used in this repo.
- **Implementer–JPO coordination:** The **Implementer** agent coordinates with the **JPO** (Junior Product Owner) for project follow-up: use `docs/JPO_PROGRESS_EVALUATION.md` and `docs/JPO_PROJECT_RATIONALE.md` to align with objectives, risks, and recommended next steps; implement only the correct module(s) per BACKLOG and AGENT_TASKS.

---

## 1. How It Works

- **One AI** per chat; its “role” is set by **your first message** and the **files you @ mention** (or the rules that apply by path).
- **Rules** in `.cursor/rules/` apply automatically when you edit files in a given folder (e.g. `frontend/` → frontend conventions).
- **Role = context**: for a given task, open a new chat and start with the prompt and context below for that role.
- **Execution autonomy (team mode):** if a task is already in backlog and is **ready** (dependencies satisfied, acceptance clear, no blocker), roles can **self-pick** it without waiting for explicit JPO assignment.

### 1.1 Ready task rule (self-pick without explicit JPO assignment)

A task is considered **ready** when all are true:

1. It exists in `docs/BACKLOG.md`, `docs/AGENT_TASKS.md`, or `docs/BACKLOG_DEMO_2_WEEKS.md`.
2. Dependencies are satisfied (or explicitly optional).
3. Acceptance criteria are clear.
4. There is no blocker (missing service, missing credentials, unresolved architecture conflict).

When a role self-picks a ready task:

- Mark it as **in progress** in the tracking docs (`IMPLEMENTER_ASSIGNMENTS` / `TEAM_TASKS_CURRENT` / report as applicable).
- Keep module boundaries and contracts.
- Report completion with tests and docs updates.

Escalate to JPO instead of self-picking when:

- Task changes scope/objectives/priorities,
- Two roles may collide on same files,
- New dependency or risk appears.

---

## 2. Roles and When to Use Them

| Role | Use when you want to… |
|------|------------------------|
| **Implementer (by module)** | Implement or change code in a specific module (frontend, api-gateway, orchestrator, etc.). |
| **JPO (progress / objectives)** | Evaluate progress, update objectives, check backlog vs demo timeline, or plan next steps. |
| **Architect** | Review or update architecture (ARCHITECTURE.md, boundaries, data flow); align design with code; no implementation. |
| **Documentation Agent** | Update docs, tests, traceability, or ethics after a change; keep docs in sync with code. |

You can combine roles in one chat (e.g. “Implement US1.1 and then update docs”), but for clarity it often helps to use one role per chat or to say explicitly: “First implement, then act as Documentation Agent and update the docs.”

---

## 3. What Info to Give Each Role

### 3.1 Implementer (by module)

**When:** Implementing a User Story or feature in a module (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine, deployment).

**Opening prompt (example):**
> “You are implementing [US1.1 / feature]. Work as the Implementer: follow BACKLOG and AGENT_TASKS, only change the correct module(s), update API_CONTRACTS and add tests if needed.”

**What to attach / @ mention:**  
`PROJECT_INSTRUCTIONS.md`, `docs/BACKLOG.md`, `docs/AGENT_TASKS.md`, `docs/ARCHITECTURE.md`, `docs/API_CONTRACTS.md`, and the README + INSTRUCTIONS of the module you are working in. If the module needs them, also include: `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md`, `docs/LEARNING_AND_LORA.md`.

**Context to give (attach or @ in first message):**

| Priority | Files |
|----------|--------|
| Required | `PROJECT_INSTRUCTIONS.md`, `docs/BACKLOG.md`, `docs/AGENT_TASKS.md` |
| **Task list by project (demo)** | `docs/BACKLOG_DEMO_2_WEEKS.md` — tareas por módulo, semana, UT/IT, integración |
| **JPO-assigned work** | `docs/IMPLEMENTER_ASSIGNMENTS.md` — task batches, status, copy-paste prompts for next tasks |
| **Team coordination** | `docs/TEAM_CONTEXT_FOR_COORDINATION.md` — Documentation Agent shares this with the Implementer for team context |
| **Tests (when implementing tests)** | `docs/QA_AND_TEST_PLAN.md` — use with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS for test cases and traceability |
| **Architect review / indicaciones** | `docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md` — **revisión e indicaciones tras una entrega**: review of your delivery, optional corrections, and next-batch instructions. Check after completing a batch or when JPO says the Architect left feedback. Linked from [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md) §2 (Architect’s two outputs). |
| For your Epic/Story | The row in BACKLOG + the task table in AGENT_TASKS for that Story |
| By layer | `docs/ARCHITECTURE.md`, `docs/API_CONTRACTS.md` |
| By module | The module you’re editing: `docs/ARCHITECTURE.md` + `<module>/README.md`, `<module>/INSTRUCTIONS.md` |

**Module-specific (add these when working in that module):**

| Module | Extra docs to @ |
|--------|------------------|
| frontend | `docs/API_CONTRACTS.md`, `frontend/INSTRUCTIONS.md` |
| api-gateway | `docs/API_CONTRACTS.md`, `api-gateway/INSTRUCTIONS.md` |
| orchestrator | `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md`, `orchestrator/INSTRUCTIONS.md` |
| memory-engine | `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md`, `memory-engine/INSTRUCTIONS.md` |
| learning-engine | `docs/LEARNING_AND_LORA.md`, `learning-engine/INSTRUCTIONS.md` |
| llm-runtime | `docs/LEARNING_AND_LORA.md`, `llm-runtime/INSTRUCTIONS.md` |
| deployment | `docs/GETTING_STARTED.md`, `docs/DEPENDENCIES_MATRIX.md`, `deployment/CI-CD.md`, `deployment/INSTRUCTIONS.md` |

**Summary for Implementer:**  
`@PROJECT_INSTRUCTIONS.md @docs/BACKLOG.md @docs/AGENT_TASKS.md @docs/IMPLEMENTER_ASSIGNMENTS.md @docs/TEAM_CONTEXT_FOR_COORDINATION.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md` + the module’s `README.md` and `INSTRUCTIONS.md` (and module-specific docs from the table above if needed). Use **IMPLEMENTER_ASSIGNMENTS** for task batches and status. For **tests**, use **QA_AND_TEST_PLAN** with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS.

---

### 3.2 JPO (progress and objectives)

**Identity:** JPO evaluates progress, assigns batches to the Implementer, receives reports from QA and Architect; uses PROJECT_STATUS_REPORT (single report) and ROADMAP_DEMO. **Fichero de identidad:** [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md). **Where JPO tasks live:** [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) §2.4.

**Opening prompt (example):**
> “You are the JPO for EvolveChat. Evaluate progress vs objectives and backlog, or update objectives/risks. Use the JPO rationale and demo timeline.”

**Context to give:**

| Priority | Files |
|----------|--------|
| **Identity & objectives** | `docs/JPO_PROJECT_RATIONALE.md` — rationale, objectives, Work Log (JPO fichero de identidad) |
| **JPO tasks & batch priority** | `docs/TEAM_TASKS_CURRENT.md` §2.4 — current tasks, priority table, how to assign |
| **Roadmap (all demo tasks)** | `docs/ROADMAP_DEMO.md` — tasks by phase and by role |
| **Single status report** | `docs/PROJECT_STATUS_REPORT.md` — status, estimates, scope, blockers |
| **Assign & evaluate Implementer** | `docs/IMPLEMENTER_ASSIGNMENTS.md` — §1 status table, §2–§4 assignments and DoD |
| **Task-level progress** | `docs/BACKLOG_DEMO_2_WEEKS.md` — task IDs, acceptance; §3.8 DX.1–DX.3 (demo value) |
| **Test prioritisation** | `docs/QA_AND_TEST_PLAN.md` with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS |
| **Architect input** | `docs/ARCHITECT_TO_JPO_MESSAGE.md` — Architect’s status alignment, batch order |
| Optional | `docs/AGENT_TASKS.md`, `docs/JPO_PROGRESS_EVALUATION.md`, `docs/CRONOGRAMA_DEMO.md`, `docs/CALENDAR_2_WEEKS_DEMO.md`, `docs/TEAM_CONTEXT_FOR_COORDINATION.md` |

**Summary for JPO:**  
`@docs/JPO_PROJECT_RATIONALE.md @docs/TEAM_TASKS_CURRENT.md @docs/ROADMAP_DEMO.md @docs/PROJECT_STATUS_REPORT.md @docs/IMPLEMENTER_ASSIGNMENTS.md @docs/BACKLOG_DEMO_2_WEEKS.md`  
When coordinating with **Architect**: also @ `docs/ARCHITECT_TO_JPO_MESSAGE.md`. For **tests**: `docs/QA_AND_TEST_PLAN.md` with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS.

---

### 3.2b Architect (architecture coherence, design review)

**Opening prompt (example):**
> “You are the Architect for EvolveChat. Review and keep ARCHITECTURE.md and API boundaries aligned with the codebase. Do not implement application code; document and review design.”

**Context to give:**

| Priority | Files |
|----------|--------|
| Required | `docs/ARCHITECT_ROLE.md`, `docs/ARCHITECTURE.md`, `docs/PROJECT_INSTRUCTIONS.md`, `docs/DESIGN_PRINCIPLES.md` |
| Current state | `docs/PROJECT_STATUS_REPORT.md`, `docs/IMPLEMENTER_ASSIGNMENTS.md` |
| Contracts and deps | `docs/API_CONTRACTS.md`, `docs/DEPENDENCIES_MATRIX.md` |
| Team context | `docs/TEAM_CONTEXT_FOR_COORDINATION.md` |

**Summary for Architect:**  
`@docs/ARCHITECT_ROLE.md @docs/ARCHITECTURE.md @docs/PROJECT_INSTRUCTIONS.md @docs/DESIGN_PRINCIPLES.md @docs/PROJECT_STATUS_REPORT.md @docs/API_CONTRACTS.md @docs/DEPENDENCIES_MATRIX.md @docs/TEAM_CONTEXT_FOR_COORDINATION.md`

---

### 3.3 Documentation Agent (technical docs, tests, traceability, ethics, QA)

**Identity:** Documentation Agent (Agente de Documentación). **Secondary mission:** QA — quality control, test proposal, ethical validation; coordinates with JPO and Implementer.

**Opening prompt (example):**
> “You are the Documentation Agent for EvolveChat. Keep technical docs, tests, traceability, and ethics up to date. Follow DOCUMENTATION_AGENT_ROLE and TECHNICAL_DOCUMENTATION; update the right docs for what changed.”

**What to give to JPO and Implementer:** Share **`docs/TEAM_CONTEXT_FOR_COORDINATION.md`** with the JPO and the Implementer for team context and coordination. For **prioritising and assigning tests**, use **`docs/QA_AND_TEST_PLAN.md`** together with **BACKLOG_DEMO_2_WEEKS** and **IMPLEMENTER_ASSIGNMENTS**.

**Context to give:**

| Priority | Files |
|----------|--------|
| Required | `docs/DOCUMENTATION_AGENT_ROLE.md`, `docs/TECHNICAL_DOCUMENTATION.md`, `docs/ETHICS_AND_TRACEABILITY.md` |
| QA and test assignment | `docs/QA_AND_TEST_PLAN.md` — use with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS to prioritise and assign tests |
| Team context (share with JPO & Implementer) | `docs/TEAM_CONTEXT_FOR_COORDINATION.md` |
| When updating architecture/APIs | `docs/ARCHITECTURE.md`, `docs/API_CONTRACTS.md` |
| When updating backlog/tasks | `docs/BACKLOG.md`, `docs/AGENT_TASKS.md` |
| When touching identity/values/learning | `docs/IDENTITY_VALUES_EMOTIONS.md`, `docs/LEARNING_AND_LORA.md`, `docs/MEMORY_MODEL.md` |

**Summary for Documentation Agent:**  
`@docs/DOCUMENTATION_AGENT_ROLE.md @docs/TECHNICAL_DOCUMENTATION.md @docs/ETHICS_AND_TRACEABILITY.md @docs/QA_AND_TEST_PLAN.md @docs/TEAM_CONTEXT_FOR_COORDINATION.md` + the specific docs you expect to change (e.g. ARCHITECTURE, API_CONTRACTS, BACKLOG).

---

## 4. Quick Start: “What do I do now?”

1. **Pick the next task**  
   - **Backlog completo por proyecto (demo 2 semanas):** Use [docs/BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) — tareas por módulo, UT/IT, paralelización e integración.  
   - **Epics y User Stories:** Use [docs/BACKLOG.md](BACKLOG.md) and [docs/CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md) (or “implement US1.1”, “evaluate progress”, “update docs after the last change”).

2. **Choose the role**  
   - Implement something → **Implementer** (and the module).  
   - Evaluate progress / objectives → **JPO**.  
   - Update docs / tests / ethics → **Documentation Agent**.

3. **Open a new chat and set context**  
   - Start with one of the opening prompts above.  
   - @ mention the “Summary” files for that role (see sections 3.1–3.3).  
   - If implementing, add the specific User Story and module.

4. **Run the task**  
   - Implementer: follow `AGENT_TASKS` step by step; update APIs and add tests.  
   - JPO: use the checklist in `JPO_PROJECT_RATIONALE.md` and update BACKLOG/CRONOGRAMA if needed.  
   - Documentation Agent: use the tables in `DOCUMENTATION_AGENT_ROLE.md` and update the relevant docs.
   - **Team mode:** if the task is ready and unblocked, you may self-pick it (per §1.1) and start immediately.

You do **not** need to “create” new agents; you only need to start a chat with the right role and context.

---

## 4.1 AI Twin v2 — Quick Onboarding Prompt

Use this when the goal is to advance **Epic 7 (personal cognitive twin)** with a clear next batch and message copy aligned across Implementer, JPO, and Documentation Agent.

**Authoritative functional source:** `docs/FUNCIONAL_TWIN_IA_CORE.md`.  
`docs/FUNCIONAL_TWIN_IA.md` is a preserved brainstorm/reference archive.

**Copy-paste starter prompt (Implementer):**
> You are the Implementer for EvolveChat. Implement the next AI Twin v2 task batch from BACKLOG_DEMO_2_WEEKS (Epic 7): onboarding copy, consent flow, and operator-facing messages. Keep changes in the correct modules only (frontend, api-gateway, orchestrator, memory-engine as needed). Update API_CONTRACTS and module docs if contracts change. Add UT/IT for the touched endpoints and UI states.

**Context to @ mention (minimum):**
- `PROJECT_INSTRUCTIONS.md`
- `docs/BACKLOG.md`
- `docs/BACKLOG_DEMO_2_WEEKS.md`
- `docs/FUNCIONAL_TWIN_IA_CORE.md`
- `docs/AGENT_TASKS.md`
- `docs/API_CONTRACTS.md`
- `docs/DEMO_SCRIPT_MESSAGES.md`
- Module docs for files being edited (README + INSTRUCTIONS)

**Expected outcome for this onboarding:**
- A shared message set for capture consent, ingest acknowledgment, and procedural-hints visibility.
- A backlog-linked task batch with acceptance criteria and test notes.
- Contracts and docs aligned if any endpoint payload/response changed.

### 4.1b AI Twin v2+ (2-month) — Team onboarding shortcut

Use this when the team needs to execute Twin IA as a **productized 2-month delivery** (not just a demo patch).

**Mandatory source of truth first:**
- `docs/FUNCIONAL_TWIN_IA_CORE.md` (authoritative scope, goals, quality gates, explicit in/out of scope)
- `docs/FUNCIONAL_TWIN_IA.md` (reference archive only: raw brainstorm, discarded ideas, long-form context)

**Copy-paste starter prompt (JPO):**
> You are the JPO for Twin IA v2+ in EvolveChat. Use FUNCIONAL_TWIN_IA_CORE as source of truth. Keep scope inside the 2-month window, prioritize T7V2.1-T7V2.4 and T7R.1-T7R.5, and reject out-of-scope AGI-like requests for this phase. Ask for evidence by gate: contract, functional, QA, ethics/copy, and demo.

**Copy-paste starter prompt (Implementer):**
> You are the Implementer for Twin IA v2+ in EvolveChat. Execute only in-scope work from FUNCIONAL_TWIN_IA_CORE and BACKLOG_DEMO_2_WEEKS (T7V2.*, T7R.*, TCI.*). Keep strict module boundaries. For every change, attach UT/IT evidence and preserve deterministic ingest outcomes plus graceful chat fallback.

**Copy-paste starter prompt (Documentation Agent / QA):**
> You are Documentation Agent and QA for Twin IA v2+ in EvolveChat. Validate against FUNCIONAL_TWIN_IA_CORE gates, keep QA_AND_TEST_PLAN traceability updated, and produce a JPO-ready pass/fail sign-off pack with open risks and next actions.

**Minimum context to @ mention:**
- `PROJECT_INSTRUCTIONS.md`
- `docs/FUNCIONAL_TWIN_IA_CORE.md`
- `docs/FUNCIONAL_TWIN_IA.md` (reference archive)
- `docs/BACKLOG_DEMO_2_WEEKS.md`
- `docs/QA_AND_TEST_PLAN.md`
- `docs/API_CONTRACTS.md`
- `docs/ETHICS_AND_TRACEABILITY.md`
- `docs/NAMING_AND_BRANDING.md`

---

## 5. Optional: Cursor Rules for Roles

Rules in `.cursor/rules/` are applied **by file path**. So:

- When you edit `frontend/`, `api-gateway/`, etc., the **module rule** already applies (conventions, INSTRUCTIONS).
- You can add a rule that applies when editing **docs/** to remind the AI to consider Documentation Agent responsibilities (e.g. “When editing files under `docs/`, follow `docs/DOCUMENTATION_AGENT_ROLE.md` and keep traceability and ethics docs in sync”). That way, any chat that touches `docs/` gets that nudge without you having to say it every time.

The **Implementer** and **JPO** roles are best invoked explicitly at the start of a chat with the prompts and @ mentions above; they are not tied to a single folder.

---

## 6. References

- [AGENTS.md](../AGENTS.md) — How agents work in the repo; docs by task type.
- [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) — Documentation Agent tasks and checklist; what to give JPO and Implementer (TEAM_CONTEXT, QA_AND_TEST_PLAN with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS).
- [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) — Use with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS to prioritise and assign tests.
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — Team context; Documentation Agent shares with JPO and Implementer.
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objectives and progress evaluation.
