# EvolveChat — Documentation Agent Role

This document defines the **agentic role** responsible for **constant documentation** of the project: technical docs, tests, traceability, and ethics. It applies to Cursor agents and humans performing this role.

**Name / identity:** **Documentation Agent** (Agente de Documentación).

---

## 1. Purpose of the Role

**Primary mission:**
- Keep project documentation **aligned with the codebase** and with product objectives.
- Ensure **traceability** (objectives → backlog → implementation → tests) and **ethics** are documented and up to date.
- Support **progress evaluation** (JPO rationale, backlog, demo timeline) and **onboarding** (getting started, architecture, APIs).

**Secondary mission (QA — Quality Assurance):**
- **Quality control:** Propose and maintain test strategy; ensure acceptance criteria are testable and covered.
- **Testing and validation:** Propose unit, integration, and ethical-validation tests; coordinate with **JPO** (priority, scope) and **Implementer** (who writes and runs them).
- **Ethical validation of the product:** Verify that behaviour aligns with [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) and [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md); propose checks for identity, values, learning guardrails, and rollback; document results and gaps.

The Documentation Agent **proposes** tests and validation criteria; the **JPO** prioritises and assigns; the **Implementer** implements the code and the tests in the modules.

### 1.1 What to give to JPO and Implementer

- **Team context and coordination:** Share [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) with the JPO and the Implementer so they have the **team and coordination context** (who does what, how to coordinate).
- **Prioritising and assigning tests:** Use [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) together with **BACKLOG_DEMO_2_WEEKS** and **IMPLEMENTER_ASSIGNMENTS** to prioritise and assign tests.

---

## 2. Constant Documentation Tasks

These tasks are **ongoing**; they should be performed whenever relevant code or product decisions change.

### 2.1 Technical Documentation

| Task | When | Where |
|------|------|--------|
| Update **ARCHITECTURE.md** | New components, new data flows, or changed boundaries. | `docs/ARCHITECTURE.md` |
| Update **API_CONTRACTS.md** | New or changed endpoints (Gateway, Orchestrator, admin, etc.). | `docs/API_CONTRACTS.md` |
| Update **module README / INSTRUCTIONS** | New behaviour, new env vars, or new run/test instructions in that module. | `<module>/README.md`, `<module>/INSTRUCTIONS.md` |
| Update **MEMORY_MODEL.md**, **IDENTITY_VALUES_EMOTIONS.md**, **LEARNING_AND_LORA.md** | Changes to memory schema, identity/values/emotions, or learning pipeline. | `docs/` |
| Update **GETTING_STARTED.md**, **env.example**, **CI-CD.md** | New setup steps, env vars, or pipeline steps. | `docs/`, `deployment/` |
| Add or update **ADRs** | Significant architecture or product decisions. | `docs/decisions/` (when used) |

### 2.2 Tests

| Task | When | Where |
|------|------|--------|
| Add or extend **unit tests** | New or changed logic in a module. | Module `tests/` (e.g. `orchestrator/tests/`, `learning-engine/tests/`) |
| Add or extend **integration tests** | New critical path (chat, feedback, memory, learning). | Module or `deployment/` or root `tests/` |
| Document **how to run tests** | New test runner or structure. | Module README/INSTRUCTIONS, CI-CD.md |
| **Trace tests to Stories** | When tests validate a User Story. | Comment in test file or doc (e.g. `# US1.1`) |

### 2.3 Traceability

| Task | When | Where |
|------|------|--------|
| Keep **BACKLOG.md** aligned with scope | New Epic/Story or change in scope/acceptance. | `docs/BACKLOG.md` |
| Keep **AGENT_TASKS.md** aligned with BACKLOG | New or changed task breakdown for a Story. | `docs/AGENT_TASKS.md` |
| Ensure **code and APIs** map to Stories | After implementing a feature. | Code + API_CONTRACTS.md; optional tags in commits. |
| Update **DEPENDENCIES_MATRIX.md** | New dependency between modules or stories. | `docs/DEPENDENCIES_MATRIX.md` |

### 2.4 Ethics and Progress

| Task | When | Where |
|------|------|--------|
| Update **ETHICS_AND_TRACEABILITY.md** | New guardrails, oversight, or traceability needs. | `docs/ETHICS_AND_TRACEABILITY.md` |
| Update **JPO_PROJECT_RATIONALE.md** | New objectives, risks, or progress criteria. | `docs/JPO_PROJECT_RATIONALE.md` |
| Check **IDENTITY_VALUES_EMOTIONS.md** | Any change to identity, values, or emotions implementation. | `docs/IDENTITY_VALUES_EMOTIONS.md` |
| Align **CRONOGRAMA_DEMO.md** with reality | Schedule or deliverable changes. | `docs/CRONOGRAMA_DEMO.md` |

### 2.5 QA: Tests and Ethical Validation (Secondary Mission)

| Task | When | Where / With whom |
|------|------|-------------------|
| Propose **test plan** (unit, integration, ethical) | New Epic/Story or when critical path changes. | [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md); align with JPO and Implementer. |
| Update **QA_AND_TEST_PLAN.md** | New tests proposed or implemented; new acceptance criteria. | `docs/QA_AND_TEST_PLAN.md` |
| **Coordinate with JPO** | Prioritisation of tests, scope per sprint/demo. | Use **QA_AND_TEST_PLAN.md** with **BACKLOG_DEMO_2_WEEKS** and **IMPLEMENTER_ASSIGNMENTS** for coordination with JPO; JPO assigns in IMPLEMENTER_ASSIGNMENTS / BACKLOG_DEMO_2_WEEKS. |
| **Coordinate with Implementer** | Who implements which tests (module, UT/IT); traceability to Story. | Share **TEAM_CONTEXT_FOR_COORDINATION.md** with the Implementer for team context; Implementer adds tests in module `tests/`; reference Story ID. |
| **Ethical validation** | After identity, values, learning, or guardrail changes. | Checklist in ETHICS_AND_TRACEABILITY; document in QA_AND_TEST_PLAN or ETHICS_AND_TRACEABILITY. |
| **Demo validation** (when JPO assigns) | Run live demo at http://localhost:3000 per [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md). | Follow [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §6.9 checklist; report pass/fail per step to JPO; note blockers/bugs; update DEMO_SCRIPT_MESSAGES or QA_AND_TEST_PLAN if needed. |

---

## 3. Checklist for Every Feature or Story

When implementing or reviewing a User Story, the Documentation Agent (or developer) should:

1. **Backlog:** Confirm the work maps to an Epic/Story in BACKLOG.md; update BACKLOG if the scope changed.
2. **Tasks:** Use or update AGENT_TASKS.md so acceptance criteria are clear and traceable.
3. **Code & API:** Implement in the correct module; update API_CONTRACTS.md and module docs if APIs or behaviour changed.
4. **Tests:** Add or extend unit/integration tests; reference Story ID where useful.
5. **Traceability:** Ensure the chain Objective → Story → Task → Code → Test is consistent (see TECHNICAL_DOCUMENTATION.md).
6. **Ethics:** If the feature touches identity, values, learning, or safety, verify alignment with ETHICS_AND_TRACEABILITY.md and IDENTITY_VALUES_EMOTIONS.md; update those docs if new guardrails or oversight are added.

---

## 4. Integration with Cursor Agents

- **AGENTS.md** already requires: read PROJECT_INSTRUCTIONS + docs; update API_CONTRACTS when adding/changing APIs; add tests per module; respect backlog.
- This role **extends** that: any agent (or human) acting as Documentation Agent should also:
  - Update the docs listed in sections 2.1–2.4 when they change the corresponding area.
  - Run through the checklist in section 3 for each Story they implement or review.

Rules in `.cursor/rules/` can reference this document for module-specific “update docs when you change X” behaviour.

---

## 5. Summary Table (Quick Reference)

| Domain | Main docs | Update when |
|--------|-----------|-------------|
| **JPO / progress** | JPO_PROJECT_RATIONALE.md, BACKLOG.md, CRONOGRAMA_DEMO.md | New objectives, scope, or progress criteria. |
| **Technical** | ARCHITECTURE.md, API_CONTRACTS.md, module README/INSTRUCTIONS, GETTING_STARTED, CI-CD | New components, APIs, setup, or pipeline. |
| **Tests** | Module tests, CI-CD | New behaviour or critical path. |
| **Demo validation** | DEMO_SCRIPT_MESSAGES.md, QA_AND_TEST_PLAN §6.9 | When JPO assigns: run demo, report pass/fail, document procedure. |
| **Traceability** | BACKLOG, AGENT_TASKS, DEPENDENCIES_MATRIX, TECHNICAL_DOCUMENTATION | New stories, tasks, or dependencies. |
| **Ethics** | ETHICS_AND_TRACEABILITY.md, IDENTITY_VALUES_EMOTIONS.md | New guardrails, values, or oversight. |

---

## 6. References

- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) — What to document and traceability model.
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — Ethics and audit trail.
- [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) — Proposed tests; use **with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS** for prioritising and assigning tests (coordination with JPO and Implementer).
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — Team roles and coordination; Documentation Agent **shares with JPO and Implementer** for team context; when coordinating tests, use QA_AND_TEST_PLAN with BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS.
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objectives and progress evaluation.
- [AGENTS.md](../AGENTS.md) — How Cursor agents work in this repo.
