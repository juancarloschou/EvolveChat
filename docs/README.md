# EvolveChat — Documentation

Central place for project documentation. **Design is complete for the PMV:** architecture, API contracts (with exact schemas), memory interface, demo path with Cursor prompts, design principles, and build order are defined. Optional items (vector DB, full LoRA pipeline, JWT) are deferred and documented as such.

## Essential (read first)

| Document | Purpose |
|----------|---------|
| [ARCHITECTURE.md](ARCHITECTURE.md) | System and component architecture, data flow, demo shortcuts |
| [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) | **Brain of God:** scientific mapping, refined layers, glossary. Use with ARCHITECTURE (data flow), IDENTITY_VALUES_EMOTIONS and MEMORY_MODEL (implementation) to master the brain of EvolveChat. |
| [BACKLOG.md](BACKLOG.md) | Epics, User Stories, dependencies, weekly deliverables |
| [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) | **Backlog completo demo 2 semanas por proyecto** (tareas por módulo, UT/IT, integración, paralelo); §1.1 Arquitectura cerebral |
| [INDICACIONES_IMPLEMENTER_JPO_BRAIN_BACKLOG.md](INDICACIONES_IMPLEMENTER_JPO_BRAIN_BACKLOG.md) | **Implementer & JPO (documento único):** instrucciones sobre arquitectura cerebral y backlog; priorización O2.3→O2.4→LE2.1→IT2.x, criterios BRAIN, checklist. Ver también [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) §1.1. |
| [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) | **Architect:** revisión del trabajo del Implementer e indicaciones (O2.1/O2.2, siguiente batch) |
| [GETTING_STARTED.md](GETTING_STARTED.md) | Local setup and run |
| [LOCAL_SETUP_PYTHON.md](LOCAL_SETUP_PYTHON.md) | **Python:** virtual environments (venv) step-by-step — do not use global Python for modules |
| [CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md) | 2-week demo timeline |
| [CALENDAR_2_WEEKS_DEMO.md](CALENDAR_2_WEEKS_DEMO.md) | **Progress meetings**: 2-week calendar (Day 1 = 6 Feb 2026, Spain time) |
| **[DEMO_PATH.md](DEMO_PATH.md)** | **Pragmatic demo path: phased steps + copy-paste Cursor prompts** |
| [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) | Scalability, resilience, security, ethics (one-pager) |

## Practical manuals (operator-ready)

| Document | Purpose |
|----------|---------|
| [MANUAL_USAGE.md](MANUAL_USAGE.md) | Day-to-day usage for chat, feedback, Twin controls, and troubleshooting |
| [MANUAL_INSTALLATION_LOCAL.md](MANUAL_INSTALLATION_LOCAL.md) | Local installation and execution guide for developers/operators |
| [MANUAL_ARCHITECTURE.md](MANUAL_ARCHITECTURE.md) | Concise architecture manual (modules, flows, responsibilities, gates) |
| [MANUAL_DEMO_VALUE.md](MANUAL_DEMO_VALUE.md) | Demo manual to show observable improvement from usage |
| [MANUAL_MARKETING.md](MANUAL_MARKETING.md) | Positioning, messaging, trust framing, and go-to-market basics |

## JPO: Rationale, objectives, and progress

| Document | Purpose |
|----------|---------|
| [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) | **JPO view**: initial reasoning, objectives, progress evaluation criteria, risks |
| [JPO_PROGRESS_EVALUATION.md](JPO_PROGRESS_EVALUATION.md) | Epic-level progress vs backlog and demo timeline; risks and next steps |
| [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) | **JPO → Implementer**: task batches, status table, assignment prompts, evaluation criteria |
| [JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md](JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md) | **JPO orders**: copy-paste prompts for Implementer and Documentation Agent; use to send task/QA orders |
| [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) | **Single report** (informe único) for status, estimates, scope, and blockers. The **Documentation Agent** maintains it; source: [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 and Implementer deliveries. Updated when §1 status, deliveries, or scope/estimates/blockers change. |
| [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) | **Planning:** marketing (naming, branding, positioning) and QA (test strategy, next steps). Single planning view; Documentation Agent maintains. Status and next steps: PROJECT_STATUS_REPORT. |
| [JPO_MESSAGE_DOC_QA_RECEPTION.md](JPO_MESSAGE_DOC_QA_RECEPTION.md) | **Doc/QA → JPO:** reception message (short + one-line, EN/ES); single report and redirect; QA, ethics, marketing summary. Copy-paste ready. |
| [JPO_PROJECT_STATUS_REPORT.md](JPO_PROJECT_STATUS_REPORT.md) | **Redirect** to [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md). JPO uses the single report for snapshot and §6 next steps. |
| [PROJECT_STATUS_SUMMARY.md](PROJECT_STATUS_SUMMARY.md) | **Redirect** to [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) (§1 summary, §2 task status, §5–§6). No duplicate content. |
| [TEAM_TASKS_CURRENT.md](TEAM_TASKS_CURRENT.md) | **Tareas para el equipo:** cada rol revisa aquí sus tareas (Implementer §2.1, Architect §2.2, Doc/QA §2.3, JPO §2.4); copy-paste prompts y detalle en cada §2.x |
| [ROADMAP_DEMO.md](ROADMAP_DEMO.md) | **Roadmap demo (JPO):** todas las tareas para la demo por fase (Done, Current, Next, Optional) y por rol; timeline y referencias. Fuente única de vista de avance. |
| [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md) | **Architect**: role, context, first tasks. **Two outputs** (§2): message to JPO and review/indicaciones to Implementer (both in docs, linked below). |
| [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) | **Architect → JPO**: full analysis (status, progress vs architecture, recommendations, batch order). Short chat/email valid; complete content here. |
| [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) | **Architect → Implementer**: revisión e indicaciones tras una entrega; review and next-batch instructions. Implementer checks this after a delivery (see AGENT_ROLES_AND_ONBOARDING). |
| [PROJECT_INSTRUCTIONS.md](../PROJECT_INSTRUCTIONS.md) | High-level development principles and module responsibilities (root) |

## Technical documentation, tests, and traceability

| Document | Purpose |
|----------|---------|
| [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) | What to document, where; tests; traceability model (requirements → code → tests) |
| [API_CONTRACTS.md](API_CONTRACTS.md) | API endpoints and contracts (high level) |
| [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md) | Module and story dependencies |
| [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) | **QA and tests**: use **with** BACKLOG_DEMO_2_WEEKS and IMPLEMENTER_ASSIGNMENTS to prioritise and assign tests; JPO assigns, Implementer implements |
| [MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md](MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md) | **QA / Marketing / Ethics:** review points and instructions per area; what to check, what to do; copy-paste summary for coordination |

## Roles and onboarding

| Document | Purpose |
|----------|---------|
| [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md) | **How to assign roles**: what to do now, which role to use, what info to give each (Implementer, JPO, Documentation Agent) |
| [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) | **Team context**: share with JPO and Implementer for coordination. For **prioritising and assigning tests**, use with [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md), BACKLOG_DEMO_2_WEEKS, and IMPLEMENTER_ASSIGNMENTS |
| [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) | **Product name**: preferred **God IA** (no “Marketing”); code-name options for promotion; coordination with JPO |
| [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md) | **Marketing, UX, PO, SEO, digital sales**: roles shared between JPO and Documentation Agent; who drives what |

## Ethics and constant documentation role

| Document | Purpose |
|----------|---------|
| [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) | Ethical principles, guardrails, human oversight, auditability (living doc) |
| [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md) | **Agentic role**: constant documentation of technical docs, tests, traceability, ethics |
| [DOCUMENTATION_AGENT_SELF_REVIEW.md](DOCUMENTATION_AGENT_SELF_REVIEW.md) | **Documentation Agent self-review**: identity, goals, progress, gaps, checklist (is documentation updated and reviewed?) |
| [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) | Identity, morals, and functional emotions |

## Supporting / task-oriented

| Document | Purpose |
|----------|---------|
| [AGENT_TASKS.md](AGENT_TASKS.md) | **Cursor agents**: concrete task breakdown per User Story |
| [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md) | How learning from errors and LoRA fit in the system |
| [MEMORY_MODEL.md](MEMORY_MODEL.md) | Episodic, semantic, vector, identity memory design |
| [COST_ESTIMATION_INFRASTRUCTURE_LICENSES.md](COST_ESTIMATION_INFRASTRUCTURE_LICENSES.md) | **Cost estimate**: infrastructure and licenses; free / low-cost options (Linux server + Azure $50/mo) |

## Optional / future

- `diagrams/` — UML, C4, sequence diagrams
- `decisions/` — ADRs (Architecture Decision Records)
- `runbooks/` — Operations and troubleshooting
