# EvolveChat — Team Context for Coordination

This document describes **who does what** in the project and how to **coordinate** with each other.

**Documentation Agent — what to give JPO and Implementer:** Share **this document** (`docs/TEAM_CONTEXT_FOR_COORDINATION.md`) with the JPO and the Implementer so they have the same **team and coordination context**. For **prioritising and assigning tests**, use **docs/QA_AND_TEST_PLAN.md** together with **BACKLOG_DEMO_2_WEEKS** and **IMPLEMENTER_ASSIGNMENTS** (JPO prioritises and assigns; Implementer implements).

**Where each role finds their current tasks:** [docs/TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) — Implementer §2.1, Architect §2.2, Documentation Agent §2.3, JPO §2.4. Revisar por su cuenta cuando quieran ver qué tienen asignado.

---

## 0. Team execution mode (self-pick when ready)

Default team policy:

- If a task is already defined in backlog and is **ready** (dependencies met, clear acceptance, no blocker), any role can **take it directly** without waiting for explicit JPO assignment.
- Roles can also propose/create a new task in backlog docs when needed (scope-preserving), then execute it if still ready and unblocked.

Minimum coordination rules:

1. Update tracking status to **in progress** in the relevant docs (`IMPLEMENTER_ASSIGNMENTS`, `TEAM_TASKS_CURRENT`, and/or `PROJECT_STATUS_REPORT` flow).
2. Respect architecture boundaries and module ownership.
3. If there is a priority conflict, shared-file collision, or scope change, stop and escalate to JPO.
4. On completion, publish evidence: tests, contract/doc updates, and residual risks.

---

## 1. Team Roles (Summary)

| Role | Primary responsibility | Coordinates with |
|------|------------------------|------------------|
| **JPO (Junior Product Owner)** | Objectives, backlog, priorities, demo timeline; assigns work to Implementer; evaluates progress. | Documentation Agent (tests, scope), Implementer (assignments, DoD), Architect (design alignment). |
| **Architect** | Architecture coherence, ARCHITECTURE.md and API_CONTRACTS aligned with code; design review for new flows; no implementation. | JPO (scope, risks), Implementer (boundaries), Documentation Agent (docs). |
| **Implementer** | Implements code and tests in the correct module(s); follows BACKLOG and AGENT_TASKS; updates API_CONTRACTS and module docs when changing APIs. | JPO (what to do next), Documentation Agent (test proposal, traceability, docs), Architect (boundaries). |
| **Documentation Agent** | Keeps docs, traceability, and ethics up to date. **Secondary:** QA — quality control, test proposal, ethical validation; documents **naming, branding, and promotion** (with JPO). Shares **marketing, UX, PO, SEO, digital sales** responsibilities with JPO (see [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md)). | JPO (priority of tests, naming, positioning), Implementer (who implements which tests). |

---

## 2. Documentation Agent (Agente de Documentación) — Context for You

**Name / identity:** Documentation Agent.

**Primary mission:**
- Keep technical documentation, tests documentation, traceability, and ethics documentation aligned with the codebase and with product objectives.
- Update ARCHITECTURE, API_CONTRACTS, BACKLOG, AGENT_TASKS, module README/INSTRUCTIONS, ETHICS_AND_TRACEABILITY, and related docs when things change.

**Secondary mission (QA):**
- **Quality control:** Propose test strategy and ensure acceptance criteria are testable.
- **Testing and validation:** Propose unit, integration, and ethical-validation tests. **Coordinate with JPO** (priority, scope) and **Implementer** (who writes and runs them).
- **Ethical validation:** Verify behaviour against ETHICS_AND_TRACEABILITY and IDENTITY_VALUES_EMOTIONS; propose checks for identity, values, learning guardrails, rollback.

**What the Documentation Agent does *not* do:**  
The Documentation Agent **proposes** tests and validation criteria; it does not implement application code. The **Implementer** implements code and tests in the modules. The **JPO** decides what is in scope and assigns tasks.

**Key docs the Documentation Agent owns or updates:**
- [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) — Role definition and checklist.
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) — What to document, traceability.
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — Ethics and audit trail.
- [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) — **Proposed** tests to coordinate with JPO and Implementer.
- [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) — Product name (God IA), code name, promotion; coordination with JPO.
- [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md) — Marketing, UX, PO, SEO, digital sales roles shared with JPO.
- This document ([TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md)) — Team context to share.

---

## 3. JPO — Context for You

**Your main docs:**
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objectives, progress criteria, risks.
- [BACKLOG.md](BACKLOG.md), [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) — What to build and when.
- [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) — Task batches, status, copy-paste prompts for the Implementer. **Current and next batch:** see IMPLEMENTER_ASSIGNMENTS §1 (status table) and §2 (execution order / JPO decisions); and [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) §0–§1 (current/next batch line, executive summary).
- [JPO_PROGRESS_EVALUATION.md](JPO_PROGRESS_EVALUATION.md) — How to evaluate progress (if present).

**Coordination with Documentation Agent:**
- The **Documentation Agent** proposes tests in [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md). You decide **priority and scope** (e.g. which tests are in the 2-week demo) and reflect that in BACKLOG_DEMO_2_WEEKS or IMPLEMENTER_ASSIGNMENTS.
- When you assign work to the Implementer, you can include “add UT/IT as in QA_AND_TEST_PLAN for this Story”.
- The Documentation Agent will keep QA_AND_TEST_PLAN and ethics docs in sync; you can ask it to review or propose tests for a given Epic/Story.
- **Marketing, UX, PO, SEO, digital sales:** These roles are shared between you and the Documentation Agent. You drive strategy, messaging, and priorities; the Documentation Agent documents naming, branding, positioning, and promotion. See [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md) and [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md).

**Coordination with Architect:** The **Architect** keeps ARCHITECTURE and API boundaries aligned with the codebase. The Architect has **two formal outputs** (see [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md) §2): (1) **Message to JPO** — full analysis in [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) (status, progress vs architecture, recommendations, batch order); (2) **Review and indicaciones to Implementer** — in [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) (revisión e indicaciones tras una entrega). A short chat/email message is still valid; the complete content is in those two files. When you assign a new flow (e.g. LE2.2 + O2.3), the Architect can review and update ARCHITECTURE.md if needed.

---

## 3b. Architect — Context for You

**Your main docs:** [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md), [ARCHITECTURE.md](ARCHITECTURE.md), [PROJECT_INSTRUCTIONS.md](../PROJECT_INSTRUCTIONS.md), [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md). For current state: [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md), [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md). Contracts: [API_CONTRACTS.md](API_CONTRACTS.md), [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md).

**Your mission:** Keep architecture docs coherent with the code; review new flows (identity in prompt, prompt tuning, admin errors); document boundaries and decisions. You do not implement application code.

**First tasks:** Read ARCHITECTURE, PROJECT_STATUS_REPORT; verify data flow matches code (Frontend → Gateway → Orchestrator → LLM + Memory; identity from Memory in Orchestrator). Update ARCHITECTURE if needed (e.g. identity/values in prompt, future prompt-tuning flow). Confirm API_CONTRACTS and DEPENDENCIES_MATRIX are up to date.

---

## 4. Implementer — Context for You

**Your main docs:**
- [PROJECT_INSTRUCTIONS.md](../PROJECT_INSTRUCTIONS.md), [BACKLOG.md](BACKLOG.md), [AGENT_TASKS.md](AGENT_TASKS.md).
- [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) — Task-level backlog; [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) — What the JPO assigned you.
- [ARCHITECTURE.md](ARCHITECTURE.md), [API_CONTRACTS.md](API_CONTRACTS.md).
- Module README and INSTRUCTIONS for the module you are editing.

**Coordination with Documentation Agent:**
- The **Documentation Agent** proposes **which tests** to write in [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md). You **implement** those tests (and any others the JPO assigns) in the correct module `tests/` folder.
- When you add a test that validates a User Story, add a comment with the Story ID (e.g. `# US1.1`) for traceability.
- If you add or change an API, update API_CONTRACTS.md and the module README/INSTRUCTIONS. The Documentation Agent can do doc updates, or you can do them; keep them in sync.
- For **ethical validation** (identity, values, learning guardrails), the Documentation Agent has proposed checks in QA_AND_TEST_PLAN §4; implement the ones the JPO has prioritised.

---

## 5. How to Use This Document

- **When onboarding** a new agent or human: give them this file + the doc for their role (JPO_PROJECT_RATIONALE / IMPLEMENTER_ASSIGNMENTS + AGENT_TASKS / DOCUMENTATION_AGENT_ROLE / ARCHITECT_ROLE).
- **When coordinating:** In team execution mode, a role can self-pick any ready, unblocked task. JPO still governs priorities and resolves conflicts. Documentation Agent proposes tests/docs → JPO prioritises when needed → Implementer executes. **Prioritising and assigning tests:** use **QA_AND_TEST_PLAN.md** together with **BACKLOG_DEMO_2_WEEKS** and **IMPLEMENTER_ASSIGNMENTS**.
- **When in doubt:** Single source of truth for architecture and backlog is `docs/`; see [docs/README.md](README.md).

---

## 6. Copy-paste coordination — Twin IA (memory-engine tests + reward model)

Use these when aligning **QA**, **Implementer**, **JPO**, and **Architect (ARQ)** after Twin core work (TCI.*, `FUNCIONAL_TWIN_IA_CORE.md` §9–13).

### 6.1 Message to JPO — local test environment (`motor`) and IT7 stack

> **JPO — Twin IA / QA coordination**  
> The memory-engine unit tests require Python deps from `memory-engine/requirements.txt` (including **Motor** for MongoDB). If anyone runs `pytest` without installing that file in their venv, collection fails with `ModuleNotFoundError: motor`. **Action:** ensure QA / Implementer run `pip install -r memory-engine/requirements.txt` before module pytest; CI should install the same file for the memory-engine job.  
> **Stack IT7.7–IT7.11** still need a live `docker-compose` run plus `deployment/tests/it7_twin_v2.py` with `GATEWAY_URL` (see `deployment/tests/README.md`). Please schedule a short “stack up” window or assign QA to record pass/fail for JPO sign-off.

### 6.2 Message to Architect (ARQ) — reward model semantics (TCI.7) — **answered**

> **Architect (ARQ) — Twin IA reward scoring**  
> Implementer added a **bounded, deterministic** per-event `reward_score` in `[-1, +1]` with a version id `twin_reward_v1` (audit hook). The formula is intentionally **minimal** (outcome + retry proxy) to meet TCI.7 without claiming a full RL policy. **Ask:** Do you want a richer, still-bounded formula (documented terms aligned with `FUNCIONAL_TWIN_IA_CORE.md` §10), or keep v1 for the demo window and defer? Please reply with scope/versioning guidance so API_CONTRACTS and MEMORY_MODEL stay aligned.

**Architect response (2026-04-24):** **Keep `twin_reward_v1` for the demo window.** Defer the richer weighted blend to **`twin_reward_v2`** when the learning-engine path actually consumes separate normalized terms. **Versioning:** new id for any formula change; never re-score persisted events under a new interpretation. **Docs updated:** `BACKLOG.md` (Epic 7), `BACKLOG_DEMO_2_WEEKS.md` §3.11, `FUNCIONAL_TWIN_IA_CORE.md` §10.2, `API_CONTRACTS.md`, `MEMORY_MODEL.md`. **Implementer:** full indicaciones and product bar in **[ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §8**.

### 6.3 Status — Twin TCI delivery → JPO / QA (2026-04-24)

**From Implementer (code state):** **TCI.1–TCI.9** are implemented (allowlist + sanitizer, deterministic ingest + idempotency, procedural path + reward `twin_reward_v1` with `reward_formula_id`, admin UI mapping + capture UX, learning-engine cohort helpers `training/twin_work_events.py`). Module/unit tests exist; **stack integration** is tracked as **IT7** in `deployment/tests/it7_twin_v2.py`.

**Ask — QA / Documentation Agent:** Run IT7 with `docker-compose` + documented env; record pass/fail in `PROJECT_STATUS_REPORT.md` and align `IMPLEMENTER_ASSIGNMENTS.md` §1 (JPO can then mark IT7 Done).

**Ask — JPO:** Close **TCI.10** (FR sign-off packet) and **T7R.5** per [T7R_PRODUCTIZATION_GATES.md](T7R_PRODUCTIZATION_GATES.md). Copy-paste messages for all roles: [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) §2.0.

---

## 7. References

- [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md) — How to assign roles and what info to give each (Implementer, JPO, Architect, Documentation Agent).
- [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md) — Architect identity, responsibilities, first tasks.
- [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) — Documentation Agent identity and QA mission; what to give JPO and Implementer (this doc + QA_AND_TEST_PLAN with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS).
- [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) — Use with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS to prioritise and assign tests (coordinate JPO + Implementer + Documentation Agent).
- [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) — JPO → Implementer task batches and status.
