# EvolveChat — Cursor Agent Automation

This file tells Cursor agents how to work in this monorepo: what to read first, how to pick tasks, and where to implement.

## 0. Advancing the demo (pragmatic path)

**To get to a working demo fast**, use **`docs/DEMO_PATH.md`**:

- It defines **phases** (spine → memory → feedback → identity/values → prompt tuning → admin → Docker).
- Each step has a **copy-paste Cursor prompt** you can give to an agent.
- Implement steps in order; each phase is testable. Start with Phase 1 (Orchestrator + Gateway + Frontend chat).

When asked to "advance the demo" or "implement the next step", open `docs/DEMO_PATH.md` and pick the next uncompleted step.

## 1. Always Do First

1. **Read context**: Open `PROJECT_INSTRUCTIONS.md` and the relevant `docs/` files (see table below).
2. **Roles and onboarding**: To assign a role (Implementer, JPO, Documentation Agent) and know what info to give, see **`docs/AGENT_ROLES_AND_ONBOARDING.md`**. The **Implementer** coordinates with the **JPO** for project follow-up (objectives, risks, next steps in `docs/JPO_PROGRESS_EVALUATION.md` and `docs/JPO_PROJECT_RATIONALE.md`).
3. **Human expert**: Juan Carlos (expert in React, .NET, Azure, Linux, Python, local LLM, APIs, Node.js, SQL, MongoDB, etc.) is the counterpart for design and implementation; identity is documented in `docs/AGENT_ROLES_AND_ONBOARDING.md` §0.
4. **Backlog**: Check `docs/BACKLOG.md` for the Epic and User Story you are implementing. Respect dependencies (e.g. Orchestrator needs LLM + Memory).
5. **Module**: Work only in the correct module folder. Do not add features to the wrong layer (e.g. do not put business logic in the API Gateway).

## 2. Where to Implement (by Epic)

| Epic | Primary modules | Supporting |
|------|------------------|-------------|
| **Backlog demo 2 sem (por proyecto)** | **See [docs/BACKLOG_DEMO_2_WEEKS.md](docs/BACKLOG_DEMO_2_WEEKS.md)** — tasks by module, parallelisation, UT/IT, integration |
| Epic 1 — Chat/UX | frontend, api-gateway, llm-runtime | orchestrator, memory-engine |
| Epic 2 — Memory | memory-engine | api-gateway, orchestrator |
| Epic 3 — Learning | learning-engine, orchestrator | frontend, llm-runtime, memory-engine |
| Epic 4 — Identity/emotions | memory-engine, orchestrator, learning-engine | llm-runtime |
| Epic 5 — Admin | frontend, memory-engine, learning-engine | api-gateway |
| Epic 6 — Deploy | deployment, all modules | — |
| Epic 7 — Personal twin | memory-engine, orchestrator, api-gateway, personal-agent, frontend (admin) | learning-engine (LoRA export), llm-runtime (`GET /adapters`) |

## 3. Docs by Task Type

| If you are… | Read these |
|--------------|------------|
| Implementing any feature | `docs/BACKLOG.md`, `docs/ARCHITECTURE.md`, module `README.md` and `INSTRUCTIONS.md` |
| Evaluating progress / objectives (JPO) | `docs/JPO_PROJECT_RATIONALE.md`, `docs/BACKLOG.md`, `docs/CRONOGRAMA_DEMO.md` |
| Documenting (technical, tests, traceability, ethics) | `docs/DOCUMENTATION_AGENT_ROLE.md`, `docs/TECHNICAL_DOCUMENTATION.md`, `docs/ETHICS_AND_TRACEABILITY.md` |
| Doing frontend | `docs/API_CONTRACTS.md`, `frontend/INSTRUCTIONS.md` |
| Doing API Gateway | `docs/API_CONTRACTS.md`, `api-gateway/INSTRUCTIONS.md` |
| Doing Orchestrator | `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md`, `orchestrator/INSTRUCTIONS.md` |
| Doing Memory Engine | `docs/MEMORY_MODEL.md`, `docs/IDENTITY_VALUES_EMOTIONS.md` |
| Doing Learning / LoRA | `docs/LEARNING_AND_LORA.md`, `learning-engine/INSTRUCTIONS.md` |
| Doing LLM Runtime | `docs/LEARNING_AND_LORA.md`, `llm-runtime/INSTRUCTIONS.md` |
| Doing deployment / CI | `docs/GETTING_STARTED.md`, `docs/DEPENDENCIES_MATRIX.md`, `deployment/CI-CD.md` |
| Breaking down work | `docs/AGENT_TASKS.md` |
| **Advancing the demo** | **`docs/DEMO_PATH.md`** (phased steps + Cursor prompts) |

## 4. Cursor Rules (Auto-Applied)

Rules in `.cursor/rules/` are applied by file pattern:

- **00-project-conventions.mdc** — Always. Monorepo, English, docs as source of truth.
- **01-frontend.mdc** — When editing `frontend/**`.
- **02-api-gateway.mdc** — When editing `api-gateway/**`.
- **03-orchestrator.mdc** — When editing `orchestrator/**`.
- **04-llm-runtime.mdc** — When editing `llm-runtime/**`.
- **05-memory-engine.mdc** — When editing `memory-engine/**`.
- **06-learning-engine.mdc** — When editing `learning-engine/**`.
- **07-deployment.mdc** — When editing `deployment/**`.
- **08-docs-when-editing-docs.mdc** — When editing `docs/**`; reminds to follow Documentation Agent role and keep traceability/ethics in sync.

When you open a file, the matching rule gives you module-specific conventions.

## 5. Task Automation Checklist

For each User Story:

1. **Identify module(s)** from the table in section 2 and from `docs/BACKLOG.md`.
2. **Check dependencies**: e.g. US1.2 needs Memory Engine; implement or mock accordingly.
3. **Implement** in the right folder; follow the module `INSTRUCTIONS.md` and the relevant `.cursor/rules` rule.
4. **Contract**: If you add or change an API, update `docs/API_CONTRACTS.md` and the affected module README.
5. **Tests**: Add or extend unit tests in the same module. Integration tests for critical paths (chat, feedback, memory) can live in `deployment/` or a dedicated `tests/` at root.

## 6. Conventions (Summary)

- **English** for code, comments, commits, APIs.
- **No secrets** in repo; use `deployment/env.example` and env/config.
- **Respect module boundaries**; do not bypass the documented architecture.
- **Backlog alignment**: New behaviour should map to an Epic/Story in `docs/BACKLOG.md` or be explicitly out-of-scope.

For a concrete task breakdown (e.g. “implement US1.1”), see `docs/AGENT_TASKS.md`.
