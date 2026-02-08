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

## Key Dependencies (Summary)

- **Orchestrator** → LLM Runtime, Memory Engine
- **Learning Engine** → Memory Engine, Orchestrator (feedback)
- **Frontend** → API Gateway → Orchestrator, Memory Engine
- **CI/CD** → All modules containerised; monorepo root

---

## Priority for Demo

1. Week 1: Chat, API Gateway, episodic memory, Docker.
2. Week 2: Feedback capture, initial LoRA, prompt tuning, minimal identity, admin panel, vector DB.

---

## Task-level backlog (by project, for agents)

For a **complete list of tasks per project** (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine, deployment) with acceptance criteria, unit/integration test markers, and integration points for the 2-week demo, see **[BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md)**. Use it to assign work in parallel (one agent per technology) or to run integration and automated tests.
