# EvolveChat — Project Instructions

This file gives **high-level instructions** for developing the EvolveChat monorepo. Use it for onboarding, Cursor/IDE context, and consistency across modules.

## 1. Development Principles

- **Monorepo**: One root repo; each module is a folder with its own stack and CI/CD.
- **English**: Code, comments, commit messages, and API contracts in English.
- **Resilience**: Design for failure (retries, circuit breakers, graceful degradation).
- **Scalability**: Stateless services where possible; state in Memory Engine and LLM runtime.
- **Security**: No secrets in code; use env/config; validate and sanitise inputs.

## 2. Module Responsibilities

| Module          | Responsibility |
|-----------------|----------------|
| **frontend**    | Chat UI, feedback (👍/👎), memory viewer, admin dashboard |
| **api-gateway** | Auth, rate limiting, routing, logging, API versioning |
| **orchestrator**| Prompt building, memory retrieval, error detection, learning triggers |
| **llm-runtime** | Inference, adapter (LoRA) loading, safety filters |
| **memory-engine**| Episodic (Mongo), semantic (SQL), vector (Qdrant/FAISS), identity (SQL) |
| **learning-engine**| Error classification, LoRA/PEFT training, prompt tuning, belief updates |
| **deployment**  | Docker, Compose, K8s, Azure scripts |

## 3. Cross-Cutting Rules

- **APIs**: REST/JSON; document with OpenAPI where applicable. Orchestrator may use gRPC to LLM if needed.
- **Config**: Per-module config (env vars / `appsettings` / YAML); no hardcoded URLs or keys.
- **Logging**: Structured logs (e.g. JSON); correlation IDs for request tracing.
- **Testing**: Unit tests per module; integration tests for critical paths (chat, feedback, memory, learning).

## 4. Learning & Model Updates

- **Prompt tuning**: Immediate; applied by Orchestrator (no weight changes).
- **LoRA**: Trained offline (e.g. weekly); versioned; rollback if metrics degrade.
- **Base model**: Frozen; only adapters and prompts change for PMV.

## 5. Cursor / Agent Automation

- **Rules**: `.cursor/rules/*.mdc` — project-wide and per-module conventions; applied automatically by file path.
- **Agent guide**: [AGENTS.md](AGENTS.md) — what to read first, where to implement per Epic, and task checklist.
- **Task breakdown**: [docs/AGENT_TASKS.md](docs/AGENT_TASKS.md) — step-by-step tasks per User Story for agents to follow.
- Root `PROJECT_INSTRUCTIONS.md` (this file) and `docs/` are the single source of truth for architecture and backlog.
- When adding features, align with [docs/BACKLOG.md](docs/BACKLOG.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md); use [docs/AGENT_TASKS.md](docs/AGENT_TASKS.md) for implementation steps.

## 6. Branches and CI/CD

- Main branch protected; feature branches per Epic/Story.
- Each module has its own build/test in CI; root pipeline runs all module pipelines or composite steps.
- Deployment: container images per module; orchestration via Docker Compose (local) or K8s (staging/prod).

## 7. Docs to Read First

1. **[docs/DEMO_PATH.md](docs/DEMO_PATH.md)** — **Pragmatic demo path:** phased steps and Cursor prompts to advance the project
2. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — System and component design (incl. demo shortcuts)
3. [docs/BACKLOG.md](docs/BACKLOG.md) — Epics, User Stories, dependencies
4. [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md) — Local setup and run
5. [docs/DESIGN_PRINCIPLES.md](docs/DESIGN_PRINCIPLES.md) — Scalability, resilience, security, ethics
6. [docs/CRONOGRAMA_DEMO.md](docs/CRONOGRAMA_DEMO.md) — 2-week demo plan
