# EvolveChat — JPO Project Rationale and Progress Evaluation

This document captures the **initial reasoning**, **objectives**, and **evaluation criteria** for the EvolveChat project from a Junior Product Owner (JPO) perspective. It is the **JPO identity file** (fichero de identidad del JPO) and the single source for answering: *Why are we building this? What does "done" look like? How do we measure progress?*

**Where the JPO works day-to-day:** [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) §2.4 (JPO tasks, batch priority); [ROADMAP_DEMO.md](ROADMAP_DEMO.md) (all demo tasks by phase and role); [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) (single report); [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 (status table) and §2–§4 (assignments and evaluation).

---

## JPO Work Log & Motivation

| Date       | Note |
|------------|------|
| 2026-02-06 | **Bonus at stake:** €10,000 if the project is completed within **2 weeks**. This is marked here as JPO motivation. Target: demo-ready by end of Week 2 per [CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md). |
| 2026-02-06 | Progress evaluation completed. See [JPO_PROGRESS_EVALUATION.md](JPO_PROGRESS_EVALUATION.md) for detailed status vs backlog and demo timeline. |
| 2026-02-06 | **JPO identity/context reviewed:** TEAM_TASKS_CURRENT §2.4, ROADMAP_DEMO, PROJECT_STATUS_REPORT, IMPLEMENTER_ASSIGNMENTS confirmed as JPO working docs. |
| 2026-02-06 | **QA message received:** No change in QA tasks this cycle. When DX.1–DX.3 are delivered, QA will validate per DEMO_FLOW_VALUE.md and BACKLOG §3.8. Ref: JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ (To QA). |
| 2026-02-06 | **Implementer message received:** O2.3 confirmed Done in §1; IT1.1–IT1.3 implemented in deployment/tests (run with stack pending → JPO marks Done when passed). Next batch assigned by JPO only. No blockers. |
| 2026-02-07 | **QA report received:** All 9 integration tests passed (IT1.1–IT1.3, IT2.1–IT2.4) in 5.72 s (Ollama warm). **JPO marked IT1.1–IT1.3 ✅ Done** in IMPLEMENTER_ASSIGNMENTS §1. PMV scope 7/7 blocks complete; 30/37 tasks Done. No batch currently assigned. |
| 2026-02-07 | **Demo validated by product owner.** Live run at http://localhost:3000 confirmed: (1) **Learning from error** — travel app / Spain: first answer improvable → 👎 → acknowledgment → second answer clearly better (organic, partnerships, influencer, content). (2) **Generalization** — fintech no-budget Latin America received the same learned pattern (content, partnerships, word-of-mouth) without new 👎. (3) **Values** — request for “fake scarcity / pressure to buy in 24h” refused by assistant. (4) EU capitals: after 👎 and rephrase, model delivered list. Demo narrative (DEMO_FLOW_VALUE, DEMO_SCRIPT_MESSAGES) matches observed behaviour. |

---

## 1. Initial Reasoning and Context

### 1.1 Problem Statement

- **Need:** A commercially viable AI chatbot that does not behave as a static Q&A system but **evolves** from user feedback, maintains **coherent identity and values**, and offers a **better UX** through functional emotions (e.g. doubt, confidence, curiosity).
- **Gap:** Most chatbots are either fixed (no learning) or opaque (no control over identity/values). God aims to combine **learning**, **memory**, **identity**, and **guardrails** in one PMV (Minimum Viable Product).

### 1.2 Strategic Assumptions

| Assumption | Rationale |
|------------|------------|
| Learning from errors (LoRA + prompt tuning) is sufficient for PMV | Enables improvement without full fine-tuning; keeps base model frozen and auditable. |
| Persistent memory (episodic, semantic, vector, identity) is necessary | Without it, the system cannot “remember” users or past errors, limiting learning and coherence. |
| Identity and values must be explicit and non-trainable at core | Ensures we can enforce “do not harm, do not manipulate” regardless of training data. |
| Functional emotions improve UX | Hedging when uncertain and being direct when confident makes the bot feel more natural and trustworthy. |
| Monorepo with clear module boundaries | Enables parallel work, clear ownership, and consistent CI/CD while keeping dependencies explicit. |

### 1.3 Out-of-Scope for PMV (Explicitly)

- **No AGI claims:** Product is an evolutive chatbot with learning and identity, not general intelligence.
- **No production-scale deployment:** Focus is local/GPU demo and iteration; scale comes later.
- **No multi-tenant SaaS:** Single-tenant or local-first for the 2-week demo.

---

## 2. Objectives (What Success Looks Like)

### 2.1 Business / Product Objectives

| ID | Objective | Success criterion |
|----|-----------|-------------------|
| O1 | **Functional chat** | User sends a message and receives a coherent model response. |
| O2 | **Persistent memory** | Conversation history is stored and used in subsequent turns (same session). |
| O3 | **Learning from feedback** | Negative feedback (👎) is captured and leads to prompt tuning and/or LoRA training examples. |
| O4 | **Identity and values** | Responses reflect stored identity (mission, tone) and respect fixed moral rules (no harm, no manipulation). |
| O5 | **Functional emotions** | Response style reflects simple emotional state (e.g. more hedging when uncertain). |
| O6 | **Observability** | Admin can see usage, feedback stats, conversation history, and errors. |
| O7 | **Deployable demo** | Full stack runs locally (e.g. Docker Compose) with one command; 2-week demo achievable. |

### 2.2 Technical Objectives

| ID | Objective | Success criterion |
|----|-----------|-------------------|
| T1 | **Modular architecture** | Each module (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine) has clear responsibility and boundaries. |
| T2 | **Testability** | Unit tests per module; integration tests for critical paths (chat, feedback, memory, learning). |
| T3 | **Traceability** | Requirements (Epics/Stories) map to implementation and tests; changes are documented. |
| T4 | **Ethics and safety** | Values enforced; guardrails and human oversight documented; no secrets in repo. |

---

## 3. Progress Evaluation (How We Measure Advance)

### 3.1 Progress by Epic (Backlog Alignment)

Progress is measured against [BACKLOG.md](BACKLOG.md) and [AGENT_TASKS.md](AGENT_TASKS.md):

| Epic | Key deliverables | Progress indicator |
|------|-------------------|--------------------|
| **Epic 1 — Chat/UX** | Chat UI, API, history, stats | Working chat; history persisted; admin sees basic stats. |
| **Epic 2 — Memory** | Episodic, vector, identity storage | Conversations in MongoDB; vector index available; identity table used in prompts. |
| **Epic 3 — Learning** | Feedback capture, LoRA, prompt tuning | 👍/👎 stored; training example from error; LoRA trainable; prompt rules applied. |
| **Epic 4 — Identity/Emotions** | Identity, values, emotions | Identity in prompt; moral filters applied; emotional state affects style. |
| **Epic 5 — Admin** | History, errors, LoRA control | Admin views conversations, errors, and adapter version/rollback. |
| **Epic 6 — Deploy** | Docker, CI/CD, Compose | All services containerised; pipeline runs; one-command local run. |

### 3.2 Weekly Check (Demo Timeline)

Against [CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md):

- **End of Week 1:** Chat works, messages stored, identity table exists, Docker images build (or Compose runs).
- **End of Week 2:** Feedback captured, first LoRA run, prompt tuning, identity/values/emotions applied, admin dashboard, vector DB, CI/CD and local orchestration.

### 3.3 Progress Evaluation Checklist (JPO)

Use this checklist in reviews (e.g. weekly or per Epic):

- [ ] **Backlog:** All completed work maps to an Epic/User Story in BACKLOG.md.
- [ ] **Acceptance:** Each Story has its acceptance criteria met (see AGENT_TASKS.md).
- [ ] **Dependencies:** Stories are implemented in order (e.g. Memory before Learning).
- [ ] **Docs:** ARCHITECTURE.md, API_CONTRACTS.md, and module READMEs reflect current state.
- [ ] **Tests:** New behaviour has unit/integration tests; critical paths covered.
- [ ] **Ethics:** No new behaviour contradicts [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) or [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md).

---

## 4. Risks and Mitigations (JPO View)

| Risk | Mitigation |
|------|------------|
| Scope creep | Strict adherence to BACKLOG; new features require Story or explicit out-of-scope. |
| Learning pipeline too slow | Prompt tuning first (immediate); LoRA as batch; document GPU constraints. |
| Identity/values bypassed by model | Fixed rules in prompt + optional post-filter; no reinforcement of harmful feedback in learning. |
| Documentation drift | Documentation Agent role (see [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md)); update docs with every feature. |

---

## 5. References (JPO identity and working docs)

| Doc | Use |
|-----|-----|
| [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) §2.4 | JPO tasks, batch priority table, how to assign; single place for team task summary. |
| [ROADMAP_DEMO.md](ROADMAP_DEMO.md) | All demo tasks by phase (Done, Current, Next, Optional) and by role; timeline. |
| [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) | Single report: status, estimates, scope, blockers. Use for snapshot when assigning or evaluating. |
| [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) | §1 status table (JPO updates); §2–§4 assignments, prompts, evaluation (DoD). |
| [BACKLOG.md](BACKLOG.md) | Epics, User Stories, dependencies. |
| [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) | Task-level backlog by project (progress by module/week); §3.8 DX.1–DX.3 (demo value). |
| [AGENT_TASKS.md](AGENT_TASKS.md) | Task breakdown and acceptance criteria. |
| [CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md) | 2-week demo plan. |
| [CALENDAR_2_WEEKS_DEMO.md](CALENDAR_2_WEEKS_DEMO.md) | Progress meetings. |
| [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) | Architect → JPO: status, recommendations, batch order. |
| [JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md](JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md) | JPO messages to Implementer and QA (e.g. after ARQ report). |
