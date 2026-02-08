# EvolveChat — Demo Roadmap (JPO)

**Single view:** all tasks for the 2-week demo, status, and who does what.  
**Source of truth for task status:** [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1.  
**Last JPO review:** 6 February 2026.

---

## 1. Roadmap overview

| Phase | Focus | Status | Owner |
|-------|--------|--------|--------|
| **Done** | Week 1 + Week 2 core (chat, identity, values, prompt tuning, admin errors, compose) | ✅ | — |
| **Current** | O2.4 (emociones); IT1.x run; QA tests with JPO | 🔄 | IMPLEM, QA, JPO |
| **Next** | IT2.1–IT2.4; LE2.1 | ☐ | JPO assigns to IMPLEM |
| **Optional** | LoRA (F2.3, L2.1, LE2.3); M2.1; D2.1 | ☐ | If time |

---

## 2. All demo tasks by phase

### 2.1 Done (no action)

| ID(s) | Description |
|-------|-------------|
| F1.1, F1.2 | Chat UI, session_id |
| G1.1, G1.2, G1.3 | POST /chat, POST /feedback, GET /health |
| O1.1, O1.2 | Chat + memory integration |
| O2.1, O2.2, O2.3, O2.4 | Identity, values, prompt-tuning rules, functional emotions in prompt |
| L1.1 | LLM inference (Ollama) |
| M1.1, M1.2, M1.3 | Episodic memory, identity table, feedback persist |
| LE2.2 | Store prompt rules, GET /rules |
| F2.1, F2.2 | 👍/👎, admin history/stats/errors |
| G2.1, G2.2, G2.3 | GET /memory/history, GET /admin/stats, GET /admin/errors |
| D1.1, D1.2 | Dockerfiles, docker-compose |
| **IT1.1–IT1.3** | **Implemented** in `deployment/tests/` (pytest); **pending run with stack** → JPO marks Done when passed. |

### 2.2 Current (this cycle)

| ID | Description | Owner | Note |
|----|-------------|--------|------|
| **O2.4** | Functional emotions in orchestrator | — | ✅ Done (2026-02-06; JPO evaluation). |
| **IT2.1–IT2.4** | Integration tests Week 2 (feedback E2E, prompt tuning, admin, full stack) | **Implementer** | Assigned; in progress. Report to JPO when done. |
| **IT1.x run** | Run `deployment/tests` with stack up; if pass → JPO marks IT1.1–IT1.3 Done | **JPO / QA** | QA running tests with JPO; results to be reported. |
| **QA** | Module tests, PROJECT_STATUS_REPORT, quality checklist | **Doc/QA** | In progress with JPO. |

### 2.3 Next (JPO assigns after IT2.x / IT1.x)

| ID(s) | Description | Est. | Owner (when assigned) |
|-------|-------------|------|------------------------|
| **LE2.1** | Training example from 👎 (input, wrong, desired) | 1–2 d | Implementer |
| **DX.1, DX.2, DX.3** | **Demo value** (learning-from-error): acknowledgment after 👎; admin evolution panel; optional error memory. Order: DX.1 → DX.2 → DX.3. | ~0.5–1 d | Implementer (when JPO assigns) |

**Order suggestion:** IT2.1–IT2.4 (batch) then LE2.1; or LE2.1 then IT2.x. **Demo value:** JPO may assign DX.1–DX.3 when appropriate (deps: O2.3, F2.2, LE2.2 ✅). Design and acceptance: [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md), [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) §1.2 and §3.8, [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §6.

### 2.4 Optional (if time before demo)

| ID(s) | Description |
|-------|-------------|
| F2.3, L2.1, LE2.3 | LoRA UI, adapter load/rollback, training script |
| M2.1 | Vector store (RAG) |
| D2.1, D2.2 | CI pipeline; compose completo doc |

---

## 3. Tasks by role (JPO assignment)

### 3.1 Implementer

| Task | Status | Action |
|------|--------|--------|
| **O2.4** | ✅ Done | Accepted by JPO (2026-02-06). ARCHITECTURE §4.3 added by Architect. |
| **IT2.1–IT2.4** | 🔄 In progress | Assigned. Add tests in deployment/tests/; **report to JPO** when done. Do not start LE2.1 or DX.1–DX.3 until JPO assigns. Prompts in IMPLEMENTER_ASSIGNMENTS §3. |
| **Next batch** | — | After IT2.x: JPO will assign LE2.1 or DX.1–DX.3. |
| **Demo value (DX.1–DX.3)** | When JPO assigns | ARQ added backlog: **DX.1** (ack after 👎), **DX.2** (admin evolution panel), **DX.3** (optional error memory). Order: DX.1 → DX.2 → DX.3. Use [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) and [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §6; tasks in BACKLOG_DEMO_2_WEEKS §3.8. |

### 3.2 QA (Documentation Agent)

| Task | Status | Action |
|------|--------|--------|
| **Tests with JPO** | 🔄 In progress | Run module tests + deployment/tests when stack up; report pass/fail to JPO. |
| **PROJECT_STATUS_REPORT** | Recurring | Keep §1, §2, §5, §6 aligned with IMPLEMENTER_ASSIGNMENTS §1. |
| **Checklist §2.3** | Recurring | After Implementer deliveries: quality, DoD, docs, traceability. |
| **When DX.1–DX.3 delivered** | When assigned | Validate demo flow against [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) and acceptance in BACKLOG_DEMO_2_WEEKS §3.8 (acknowledgment, evolution panel, error memory if DX.3). |

### 3.3 Architect (ARQ)

| Task | Status | Action |
|------|--------|--------|
| **Now** | Optional | No blocking task. If active: re-read PROJECT_STATUS_REPORT + IMPLEMENTER_ASSIGNMENTS §1; keep ARCHITECT_TO_JPO_MESSAGE updated (state, debt, next batches). |
| **After O2.4** | When delivered | Revisar ARCHITECTURE: añadir §4.3 "Functional emotions" o ref. BRAIN_ARCHITECTURE_SCIENCE §8; actualizar ARCHITECT_TO_JPO_MESSAGE. |
| **After LE2.1 / IT2.x** | When delivered | Revisar ARCHITECTURE §4 y API_CONTRACTS; DEPENDENCIES_MATRIX si hay cambios. |

### 3.4 JPO

| Task | Status | Action |
|------|--------|--------|
| **QA results** | Waiting | When QA reports test results → mark IT1.1–IT1.3 Done in IMPLEMENTER_ASSIGNMENTS §1 if passed. |
| **O2.4** | ✅ Done | Evaluated 2026-02-06; marked Done; next batch IT2.1–IT2.4 assigned. |
| **IT2.1–IT2.4** | Waiting | When Implementer reports → evaluate (DoD §4), mark IT2.x Done; assign next batch (LE2.1 or DX.1–DX.3). |
| **Next batch** | — | Assign explicitly in TEAM_TASKS_CURRENT §2.4 or IMPLEMENTER_ASSIGNMENTS after O2.4 (and optionally after IT1.x Done). |
| **Calendar** | Recurring | Revisar PROJECT_STATUS_REPORT y CALENDAR_2_WEEKS_DEMO para reuniones. |

---

## 4. Timeline (target demo 20 Feb 2026)

| Window | Goal |
|--------|------|
| **Now** | O2.4 in progress (IMPLEM); QA tests with JPO; IT1.x run when possible. |
| **After O2.4** | JPO marks O2.4 Done; assigns IT2.1–IT2.4 or LE2.1. ARQ reviews ARCHITECTURE (emociones). |
| **After IT2.x / LE2.1** | Demo flow complete: chat, memory, identity, values, prompt tuning, feedback, admin, integration tests. |
| **19 Feb** | Demo readiness check (CALENDAR_2_WEEKS_DEMO). |
| **20 Feb** | Demo. |

---

## 5. References

- **Status table:** [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1  
- **Team tasks by role:** [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) §2.1–§2.4  
- **Single status report:** [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md)  
- **Backlog detail:** [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md)  
- **Calendar:** [CALENDAR_2_WEEKS_DEMO.md](CALENDAR_2_WEEKS_DEMO.md)
