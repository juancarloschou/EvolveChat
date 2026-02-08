# EvolveChat — Technical Documentation Policy

This document defines **what** to document, **where**, and how **tests** and **traceability** are maintained. It supports the constant documentation responsibility of the Documentation Agent role.

---

## 1. Scope of Technical Documentation

Technical documentation covers:

- **Architecture and design** — Components, data flow, resilience (see [ARCHITECTURE.md](ARCHITECTURE.md)).
- **APIs** — Endpoints, request/response shapes, versioning (see [API_CONTRACTS.md](API_CONTRACTS.md)).
- **Module behaviour** — Each module’s README and INSTRUCTIONS.md.
- **Data and memory** — Schemas, storage choices (see [MEMORY_MODEL.md](MEMORY_MODEL.md), [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)).
- **Learning pipeline** — LoRA, prompt tuning, error classification (see [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md)).
- **Deployment and ops** — Docker, CI/CD, env vars (see [GETTING_STARTED.md](GETTING_STARTED.md), [deployment/CI-CD.md](../deployment/CI-CD.md)).
- **Decisions** — When added: ADRs in `docs/decisions/`.

---

## 2. Where to Document

| Content | Location | Owner |
|---------|----------|--------|
| System architecture, data flow | `docs/ARCHITECTURE.md` | Any; keep in sync with code. |
| API contracts (Gateway ↔ Orchestrator, etc.) | `docs/API_CONTRACTS.md` | API Gateway / Orchestrator changes. |
| Epics, User Stories, dependencies | `docs/BACKLOG.md` | JPO / product. |
| Task breakdown per Story | `docs/AGENT_TASKS.md` | Aligned with BACKLOG. |
| Per-module behaviour, setup, conventions | `<module>/README.md`, `<module>/INSTRUCTIONS.md` | Module owner / agent. |
| Memory and identity design | `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md` | Memory / Orchestrator. |
| Learning and LoRA | `docs/LEARNING_AND_LORA.md` | Learning Engine. |
| Local setup, run, env | `docs/GETTING_STARTED.md`, `deployment/env.example` | Deployment / dev. |
| CI/CD and pipelines | `deployment/CI-CD.md`, pipeline configs | Deployment. |
| Architecture decisions | `docs/decisions/` (ADRs) | When significant decisions are made. |

---

## 3. Testing Documentation

### 3.1 Test Levels

| Level | Location | Purpose |
|-------|----------|---------|
| **Unit** | Per module (e.g. `frontend/tests/`, `orchestrator/tests/`, `learning-engine/tests/`) | Isolate logic; fast feedback. |
| **Integration** | Per module or `deployment/` / root `tests/` | Chat flow, feedback, memory, learning paths. |
| **E2E** | Optional; `deployment/` or dedicated e2e folder | Full stack; demo scenario. |

### 3.2 What to Document for Tests

- **Per module:** README or INSTRUCTIONS must state how to run tests (e.g. `npm test`, `dotnet test`, `pytest`).
- **CI:** Pipeline runs these commands; see [deployment/CI-CD.md](../deployment/CI-CD.md).
- **Coverage:** Critical paths (chat, feedback, memory write/read, learning trigger) must have integration tests; document in BACKLOG/AGENT_TASKS acceptance.

### 3.3 Test Naming and Traceability

- **Unit tests:** Name after component/function (e.g. `test_build_prompt_includes_identity`, `ChatController_Post_ReturnsResponse`).
- **Integration tests:** Name after flow or Story (e.g. `test_chat_flow_returns_response`, `test_feedback_persisted_for_learning`).
- **Traceability:** In test files or adjacent docs, reference User Story ID where relevant (e.g. `# US1.1`, `# US3.1`).

---

## 4. Traceability Model

### 4.1 Chain

```
Objective (JPO_PROJECT_RATIONALE.md)
    → Epic / User Story (BACKLOG.md)
        → Task steps (AGENT_TASKS.md)
            → Code (modules) + API (API_CONTRACTS.md)
                → Tests (unit + integration)
                    → Ethics / safety (ETHICS_AND_TRACEABILITY.md)
```

### 4.2 Rules

- **Every delivered feature** should map to at least one User Story in BACKLOG.md.
- **Every new or changed API** must be reflected in API_CONTRACTS.md (and module README if needed).
- **Critical paths** (chat, feedback, memory, learning, identity) must have tests; tests should reference Story ID where useful.
- **Behaviour that touches identity, values, or learning** must be checked against [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md).

### 4.3 When to Update

| Event | Update |
|-------|--------|
| New Epic/Story | BACKLOG.md; optionally AGENT_TASKS.md. |
| Implement Story | Code; API_CONTRACTS.md if API changed; tests; module README/INSTRUCTIONS if behaviour changes. |
| New test file or critical test | Add Story ID in comment or doc if it validates a Story. |
| New dependency between modules | DEPENDENCIES_MATRIX.md, ARCHITECTURE.md. |
| New deployment step or env var | GETTING_STARTED.md, deployment/CI-CD.md, env.example. |

---

## 5. Diagrams and ADRs (Optional / Future)

- **Diagrams:** `docs/diagrams/` — UML, C4, sequence diagrams when added.
- **ADRs:** `docs/decisions/` — Architecture Decision Records for significant technical or product decisions (e.g. “Why LoRA and not full fine-tuning?”).

---

## 6. References

- [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) — Who updates what and when.
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — Ethics and audit trail.
- [AGENTS.md](../AGENTS.md) — Agent checklist (contracts, tests, backlog).
