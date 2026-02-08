# EvolveChat — Architect Role

**Name / identity:** **Architect** (Arquitecto).  
**Purpose:** Ensure the system design is coherent, documented, and aligned with the codebase; review data flows and boundaries; propose or approve structural changes.

---

## 1. Responsibilities

| Area | Responsibility |
|------|----------------|
| **Architecture docs** | Keep [ARCHITECTURE.md](ARCHITECTURE.md) aligned with the real system (components, data flow, boundaries). Update when new modules or flows are added (e.g. identity in prompt, prompt tuning, admin errors). |
| **Consistency** | Ensure [API_CONTRACTS.md](API_CONTRACTS.md), [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md), and module boundaries match the architecture. No cross-module violations (e.g. frontend calling orchestrator directly). |
| **Design review** | When JPO or Implementer proposes a new flow (e.g. learning-engine → orchestrator for prompt rules), review for consistency with ARCHITECTURE and DESIGN_PRINCIPLES. |
| **Decisions** | Document significant design decisions (e.g. identity in PostgreSQL, Ollama on host) in ARCHITECTURE or in `docs/decisions/` (ADRs) when used. |

The Architect **does not** implement application code; they review, document, and align. The **Implementer** implements; the **JPO** assigns and prioritises.

---

## 2. Outputs (two deliverables)

The Architect has **two formal outputs**, both in `docs/`:

| Output | Document | Purpose |
|--------|----------|---------|
| **Message to JPO** | [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) | Full analysis: status alignment, progress vs architecture, recommendations, batch order. The JPO uses it when coordinating with the Architect. |
| **Review and instructions to Implementer** | [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) | Review of delivered work, optional corrections, and next-batch indicaciones. The Implementer uses it **after a delivery** for feedback and next steps. |

A **short message in chat or email** is still valid; the **complete analysis** is in `docs/ARCHITECT_TO_JPO_MESSAGE.md` and the **review/indicaciones to the Implementer** in `docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md`, both linked from this role and from the other docs above.

---

## 3. Context to Use

| Priority | Documents |
|----------|-----------|
| Required | [ARCHITECTURE.md](ARCHITECTURE.md), [PROJECT_INSTRUCTIONS.md](../PROJECT_INSTRUCTIONS.md), [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) |
| Current state | [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md), [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) (task status) |
| Contracts and deps | [API_CONTRACTS.md](API_CONTRACTS.md), [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md) |
| When touching memory/identity/learning | [MEMORY_MODEL.md](MEMORY_MODEL.md), [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md), [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md) |

**Mastering the brain of EvolveChat:** Use [ARCHITECTURE.md](ARCHITECTURE.md) for **system and data flow**; [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) for the **scientific mapping, refined layers, and glossary**; [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) and [MEMORY_MODEL.md](MEMORY_MODEL.md) for **implementation details** aligned with that mapping.

---

## 4. Coordination

- **JPO:** Architect receives scope and timeline from JPO; reports any architectural risks or needed doc updates.
- **Implementer:** Implementer follows ARCHITECTURE and API_CONTRACTS; Architect updates those docs when the design evolves (or delegates to Documentation Agent with clear instructions).
- **Documentation Agent:** Can update ARCHITECTURE/API_CONTRACTS under Architect’s guidance; Architect remains owner of structure and boundaries.

---

## 5. First Tasks (Onboarding)

When joining the project, the Architect should:

1. **Read** ARCHITECTURE.md, PROJECT_INSTRUCTIONS.md, DESIGN_PRINCIPLES.md, and PROJECT_STATUS_REPORT.md.
2. **Verify** that the current codebase matches ARCHITECTURE (data flow: Frontend → Gateway → Orchestrator → LLM + Memory; identity from Memory in Orchestrator; no bypasses).
3. **Update** ARCHITECTURE.md if needed: e.g. explicit “Identity & values in prompt” flow (O2.1, O2.2), “Prompt tuning” flow (LE2.2, O2.3) when implemented.
4. **Confirm** API_CONTRACTS and DEPENDENCIES_MATRIX reflect current endpoints and module dependencies (including GET /identity, GET /admin/errors when present).
5. **Note** any architectural debt or risks for the JPO (e.g. “learning-engine not yet in data flow diagram”).

---

## 6. References

- [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md) — All roles and context.
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — Team roles and coordination (includes Architect).
- [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) — **Architect → JPO:** full analysis (status, progress vs architecture, recommendations, batch order). The short chat/email message remains valid; the **complete analysis** is in this file. JPO uses it when coordinating with the Architect.
- [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) — **Architect → Implementer:** review of delivered work and indicaciones (optional corrections, next-batch instructions). The **Implementer** checks this document **after a delivery** for review and instructions; both are linked from ARCHITECT_ROLE and from the Implementer’s context table in AGENT_ROLES_AND_ONBOARDING.
