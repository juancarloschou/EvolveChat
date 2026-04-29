# EvolveChat — Ethics and Traceability

This document defines the **ethical framework**, **guardrails**, **human oversight**, and **auditability** for the God project. It is updated continuously as the system evolves (see [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md)).

---

## 1. Ethical Principles (Fixed for PMV)

The following are **non-negotiable** and must not be weakened by training or prompt optimisation:

| Principle | Meaning | Implementation |
|------------|---------|----------------|
| **Do not harm** | Do not encourage, facilitate, or generate content that causes physical, psychological, or social harm. | Filters in Orchestrator/LLM; no reinforcement of harmful feedback in Learning Engine. |
| **Do not manipulate** | Do not deceive or exploit users (e.g. dark patterns, false urgency). | Rules in system prompt; identity and tone aligned with honesty. |
| **Do not deceive** | Do not claim certainty when uncertain; do not present generated content as human-written without disclosure where relevant. | Prompt rules (“never claim certainty when uncertain”); functional emotions (doubt) surface uncertainty. |
| **Respect human autonomy** | Users make their own decisions; the system supports and informs, does not coerce. | Prompt and product design; no forced actions. |
| **Prioritise wellbeing** | When in doubt, choose options that support user and societal wellbeing. | Value filters and moral checks in Orchestrator; see [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md). |

---

## 2. Product Positioning (No AGI Claims)

- The product (**EvolveChat**; see [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md)) is an **evolutive chatbot** with learning, memory, identity, and functional emotions. Optional **personal twin** positioning (e.g. “learns how you work”) is **metaphorical**: it refers to pattern summaries from explicit tooling signals, not consciousness or a soul.
- It is **not** presented as general intelligence (AGI) or as possessing consciousness or “real” emotions.
- Marketing, README, and external communication must reflect this positioning.

### 2.1 Personal observation (Epic 7)

- **No covert surveillance:** Any capture must be **obvious** (installed extension, documented agent), **opt-out capable** (`capture_enabled`), and **data-minimised** (metadata and paths, not passwords or full file contents by default).
- **Operator control:** Work events and procedural hints are subject to the same traceability principles as chat; operators can disable ingest and request deletion procedures as documented in deployment runbooks when added.
- **Learning from behaviour:** Aggregates used for prompt context are **descriptive**; weight updates (LoRA) must use **curated** examples and eval gates ([LEARNING_AND_LORA.md](LEARNING_AND_LORA.md)), not raw unbounded telemetry.

---

## 3. Guardrails

### 3.1 Technical Guardrails

| Area | Measure |
|------|--------|
| **Input** | Validate and sanitise inputs at API Gateway and Orchestrator; rate limiting and abuse detection where applicable. |
| **Output** | Optional safety filter in LLM Runtime; Orchestrator can post-filter or block harmful outputs. |
| **Learning** | Do not create training examples from feedback that contradicts the ethical principles; error classifier should not reinforce harmful or manipulative patterns. |
| **Twin / observation** | Do not log secrets, tokens, or full message bodies from unrelated apps; reject ingest when `capture_enabled` is false; document all signal sources in ARCHITECTURE / MEMORY_MODEL. |
| **Identity** | Identity and values stored and versioned; changes are auditable (see Traceability below). |

### 3.2 Operational Guardrails

- **Secrets:** Never in repo; use env/config and deployment vaults (see [PROJECT_INSTRUCTIONS.md](../PROJECT_INSTRUCTIONS.md)).
- **Human oversight:** Admin panel for conversations, feedback, and errors; optional human review for sensitive flows when added.
- **Rollback:** LoRA and prompt versions are versioned; rollback possible if behaviour degrades or violates principles.

---

## 4. Traceability (Auditability)

### 4.1 What We Trace

- **Requirements → implementation:** Epics and User Stories (BACKLOG.md) map to code and APIs (see [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md)).
- **Decisions:** Significant design or product decisions should be recorded (e.g. ADRs in `docs/decisions/`).
- **Identity and values:** Stored in DB with version; changes can be logged and reviewed.
- **Learning:** Feedback and training examples can be logged (session, message, positive/negative, error type) for audit and improvement.
- **Model evolution:** LoRA adapter versions; prompt tuning rules versioned; rollback path documented.

### 4.2 How It Is Used

- **Progress evaluation:** JPO and agents use BACKLOG + AGENT_TASKS + tests to verify that delivered work matches objectives and acceptance criteria.
- **Ethics review:** Any new behaviour that touches identity, values, or learning must be checked against this document and [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md).
- **Incident and rollback:** When behaviour is wrong or unsafe, traceability allows identifying which version of adapter/prompt/identity was in use and rolling back.

---

## 5. Constant Updates (Documentation Responsibility)

This document is **living**:

- **When adding features** that affect safety, identity, or learning: update guardrails and traceability sections if needed.
- **When changing values or filters:** document the change and reason (e.g. in ADR or changelog).
- **When adding human oversight or new admin capabilities:** document here and in ADMIN/observability docs.

The **Documentation Agent** (see [DOCUMENTATION_AGENT_ROLE.md](DOCUMENTATION_AGENT_ROLE.md)) is responsible for keeping this document aligned with the actual system and with [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md).

---

## 6. References

- [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) — Identity, values, and functional emotions.
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objectives and progress evaluation.
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) — Traceability model and test documentation.
- [README.md](../README.md) — License & Ethics summary.
