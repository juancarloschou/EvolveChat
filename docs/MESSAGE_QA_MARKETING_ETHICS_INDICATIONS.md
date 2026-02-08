# QA, Marketing & Ethics — Review Points and Indications

**JPO / Documentation Agent** — What to **review** and what **instructions** to follow for QA, Marketing, and Ethics. Single reference for coordination and copy-paste summary.

**Last updated:** 2026-02-06.

---

## 1. QA

### 1.1 Review

- **UT scope per module:** [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §2 — frontend, api-gateway, orchestrator, memory-engine, learning-engine, llm-runtime, deployment; how to run: `npm test`, `dotnet test`, `pytest`.
- **IT1.x / IT2.x:** QA_AND_TEST_PLAN §3 — IT1.1–IT1.3 (chat E2E, memory in chat, health), IT2.1–IT2.4 (feedback E2E, prompt tuning, admin, full stack); how to run after docker-compose up or in CI.
- **Traceability tests ↔ Stories:** QA_AND_TEST_PLAN §4 — Test ID / scope mapped to User Story and task ID; Implementer adds Story/task ID in test name or comment.
- **Functional test plan (§6):** QA_AND_TEST_PLAN §6 — Chat, memory, feedback, admin, identity/values (O2.1/O2.2), prompt tuning (LE2.2/O2.3), deployment; pass/fail criteria and steps; §6.7 documentation checklist after deliveries.
- **Status:** [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 and [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) — task status, next batches, estimates, scope, blockers.

### 1.2 Indications

- **Single planning view for QA:** Use [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) **§2** as the single view for QA planning (current state, next steps, who does what).
- **Prioritisation:** Use [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) **together with** [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) and [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) to prioritise and assign tests; JPO assigns, Implementer implements.
- **Order:** IT1.1–IT1.3 are **ready to run or implement** (stack, O2.1/O2.2, G2.3/F2.2 done); then IT2.x **after** LE2.2/O2.3.
- **After each delivery:** Update **traceability** (tests ↔ Stories/task IDs in QA_AND_TEST_PLAN §4 and in test files); Documentation Agent keeps QA_AND_TEST_PLAN and PLANNING_MARKETING_AND_QA §2 in sync.
- **Global status:** Use **only** [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) for project status, estimates, scope, and blockers (single report).

---

## 2. Marketing

### 2.1 Review

- **Product name:** **God IA** — decided ([NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) §1).
- **Public name:** Pending JPO decision (options: GIA, Evolve IA, Context IA, Guide IA, etc.; NAMING_AND_BRANDING §2).
- **Positioning:** Evolutive chatbot with learning, memory, identity, values; **no AGI** ([ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) §2).
- **Constraints:** No AGI claims; no manipulation; do not deceive; respect human autonomy and wellbeing (ETHICS_AND_TRACEABILITY, [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)).

### 2.2 Indications

- **Single planning view for Marketing:** Use [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) **§1** as the single view for marketing planning (current state, next steps, constraints).
- **JPO decisions:** Document in [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) the JPO’s decisions: **public/code name** and **positioning one-liner** (§2); Documentation Agent updates when decided.
- **Do not publish:** Any message that claims **AGI**, **consciousness**, or **“real” emotions**; product is an evolutive chatbot with functional emotions and learning (see ETHICS_AND_TRACEABILITY §2).

---

## 3. Ethics

### 3.1 Review

- **Principles (§1):** [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) §1 — Do not harm; do not manipulate; do not deceive; respect human autonomy; prioritise wellbeing. Non-negotiable for PMV.
- **Positioning (§2):** Product = God IA, evolutive chatbot; not AGI; not consciousness or “real” emotions; marketing and external communication must reflect this.
- **Guardrails (§3):** Technical (input/output validation, learning must not reinforce harm/manipulation, identity/values versioned); operational (secrets not in repo, human oversight, rollback for prompts/LoRA).
- **Traceability (§4):** Requirements→implementation; decisions (ADRs); identity/values versions; learning/feedback logs; model evolution (LoRA, prompt rules).

### 3.2 Indications

- **Keep ETHICS_AND_TRACEABILITY up to date** when **identity**, **learning**, or **safety** change; Documentation Agent maintains alignment with [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) and the actual system.
- **Document changes** in values or filters (e.g. ADR or changelog); see ETHICS_AND_TRACEABILITY §5.
- **Before closing or releasing** a feature that touches identity, values, or learning: **review the new behaviour against this document** (principles and guardrails); use ETHICS_AND_TRACEABILITY as the **single reference** for principles and guardrails.

---

## 4. Transversal

- **Single status report:** [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) is the **single report** for status, estimates, scope, and blockers. JPO uses it for snapshot and next steps; [JPO_PROJECT_STATUS_REPORT.md](JPO_PROJECT_STATUS_REPORT.md) redirects to it. Documentation Agent maintains PROJECT_STATUS_REPORT when [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 or deliveries change.
- **Coordination:** Share [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) with JPO and Implementer for team context; for test prioritisation/assignment use it with QA_AND_TEST_PLAN, BACKLOG_DEMO_2_WEEKS, and IMPLEMENTER_ASSIGNMENTS.
- **Documentation checklist after deliveries:** After each Implementer delivery, apply the checklist in [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) **§6.7** (ARCHITECTURE, API_CONTRACTS, GETTING_STARTED, deployment, module READMEs, MEMORY_MODEL, IDENTITY_VALUES_EMOTIONS, BACKLOG/AGENT_TASKS, ETHICS_AND_TRACEABILITY, IMPLEMENTER_ASSIGNMENTS). See also [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md).

---

## 5. Summary — Copy-paste for JPO / coordination

**Short block (QA, Marketing, Ethics + link to this document):**

> **QA:** Use [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) §2 as single QA planning view; prioritise with QA_AND_TEST_PLAN + BACKLOG_DEMO_2_WEEKS + IMPLEMENTER_ASSIGNMENTS. Order: IT1.1–IT1.3 ready to run/implement, then IT2.x after LE2.2/O2.3. Update traceability after each delivery. Global status only in [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md).  
> **Marketing:** Use PLANNING_MARKETING_AND_QA §1 as single view. Product name God IA; public name and one-liner pending JPO — document in NAMING_AND_BRANDING. No AGI, no consciousness, no “real” emotions in any published message.  
> **Ethics:** [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) is the single reference (principles §1, positioning §2, guardrails §3, traceability §4). Keep it updated when identity/learning/safety change; document value/filter changes (ADR/changelog); review new behaviour against it before closing or releasing.  
> **Full review points and indications:** [MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md](MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md).

**One-line:**

> QA/Marketing/Ethics: planning views in PLANNING_MARKETING_AND_QA §1 and §2; principles and guardrails in ETHICS_AND_TRACEABILITY; status only in PROJECT_STATUS_REPORT. Full indications: [MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md](MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md).

---

## 6. References

| Document | Purpose |
|----------|---------|
| [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) | UT/IT scope, traceability, functional plan §6, checklist §6.7 |
| [PLANNING_MARKETING_AND_QA.md](PLANNING_MARKETING_AND_QA.md) | Single planning view: §1 Marketing, §2 QA |
| [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) | Principles, positioning, guardrails, traceability (single reference) |
| [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) | Single report: status, estimates, scope, blockers |
| [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) | Team context for JPO and Implementer |
| [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) | Product name, public name, positioning (document JPO decisions here) |
