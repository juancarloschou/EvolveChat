# Marketing, UX, PO, SEO, and Digital Sales — Role Assignment and Coordination

This document defines how **marketing expert**, **UX**, **PO (Product Owner)**, **SEO**, and **digital sales** responsibilities are **shared and coordinated** between the **JPO** and the **Documentation Agent**. It is the single place to check who drives what and how to align.

---

## 1. Principle: Roles Assumed Between JPO and Documentation Agent

These roles are **not** separate hires; they are **assumed and coordinated** between:

| Role | Primary driver | Support / documentation |
|------|----------------|--------------------------|
| **PO (Product Owner)** | **JPO** | Documentation Agent keeps backlog, rationale, and acceptance criteria documented and traceable. |
| **Marketing expert** | **JPO** (strategy, messaging, channels) | Documentation Agent documents naming, branding, positioning, and promotion decisions (see [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md)). |
| **UX** | **JPO** (priorities, user flows) | Documentation Agent documents UX assumptions, test plans (e.g. functional test plan for chat/feedback/admin), and consistency with API_CONTRACTS and frontend behaviour. |
| **SEO** | **JPO** (keywords, content strategy) or **Documentation Agent** (content structure) | Documentation Agent can propose and document SEO-related content structure, meta, and copy placeholders; JPO approves and prioritises. |
| **Digital sales** | **JPO** (offers, funnel, CTAs) | Documentation Agent documents value proposition, positioning, and any sales-related copy or flows that affect product/docs. |

**Coordination:** JPO takes **final decisions** on positioning, messaging, and priorities; Documentation Agent **documents** decisions, keeps naming/branding and ethics docs in sync, and proposes structure (e.g. test plans for UX, SEO content outline).

---

## 2. Responsibility Matrix (Quick Reference)

| Area | JPO | Documentation Agent |
|------|-----|----------------------|
| **Product name and positioning** | Decide public name, code name, one-liner. | Document in NAMING_AND_BRANDING; update IDENTITY_VALUES_EMOTIONS and ETHICS_AND_TRACEABILITY. |
| **Backlog and scope** | Prioritise Epics/Stories; assign to Implementer. | Keep BACKLOG, AGENT_TASKS, BACKLOG_DEMO_2_WEEKS aligned and traceable. |
| **UX and flows** | Define user flows, acceptance criteria for chat/feedback/admin. | Document in QA_AND_TEST_PLAN (functional test plan); ensure API_CONTRACTS and frontend behaviour are documented. |
| **Marketing messaging** | Define value proposition, tone, key messages. | Document in NAMING_AND_BRANDING or a short “Messaging” section; keep consistent with IDENTITY_VALUES_EMOTIONS (tone, mission). |
| **SEO** | Prioritise keywords and content strategy. | Propose and document content structure, meta, placeholders; update when product/positioning changes. |
| **Digital sales** | Define offers, funnel, CTAs. | Document value prop and any copy/flows that affect product or docs. |
| **Promotion and go-to-market** | Decide channels, timeline, and promotion mode. | Document in NAMING_AND_BRANDING (§2) and here; align with ethics (no AGI claims, no manipulation). |

---

## 3. Coordination Rituals (Suggested)

- **Naming / branding:** When the JPO decides the public name or code name, the Documentation Agent updates [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) and, if needed, [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) and [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md).
- **UX / flows:** When new user flows or acceptance criteria are agreed, the Documentation Agent updates the functional test plan in [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) and API_CONTRACTS if endpoints change.
- **Marketing / SEO / sales:** When messaging or positioning is fixed, the Documentation Agent records it in NAMING_AND_BRANDING or a dedicated “Messaging” subsection so all agents and humans use consistent wording (and respect ETHICS_AND_TRACEABILITY).

---

## 4. Ethics and Positioning (Non-Negotiable)

All marketing, UX, PO, SEO, and sales decisions must align with:

- **No AGI claims** — Product is an evolutive chatbot with learning and identity (see [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md)).
- **No manipulation** — Do not deceive or use dark patterns; respect human autonomy and wellbeing (see [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)).

The Documentation Agent keeps these docs in sync with any new messaging or positioning.

---

## 5. References

- [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) — Preferred name “God IA”; code name and promotion.
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — JPO, Implementer, Documentation Agent roles.
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objectives and progress.
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — Ethics and product positioning.
