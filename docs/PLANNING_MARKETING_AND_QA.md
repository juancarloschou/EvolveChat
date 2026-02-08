# Planning — Marketing & QA

**Documentation Agent** — Single planning view for **marketing** (naming, branding, positioning, go-to-market) and **QA** (test strategy, prioritisation, next steps). Updated when IMPLEMENTER_ASSIGNMENTS, NAMING_AND_BRANDING, or QA_AND_TEST_PLAN change.

**Last updated:** 2026-02-06.

---

## 1. Marketing planning

### 1.1 Current state

| Item | Status | Reference |
|------|--------|-----------|
| **Product name** | **God IA** (no “Marketing”) — decided | [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) §1 |
| **Public / code name** | **Not decided** — options: GIA, Evolve IA, Context IA, Guide IA, etc. | NAMING_AND_BRANDING §2 |
| **Positioning statement** | Not finalised; product = evolutive chatbot, learning, memory, identity, values | [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) |
| **Channels / promotion** | Not defined | To align with JPO |
| **Messaging (value prop, tone)** | Aligned with IDENTITY_VALUES_EMOTIONS (mission, tone); no AGI claims, no manipulation | [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md), [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md) |

### 1.2 Next steps (JPO + Documentation Agent)

- **JPO:** Decide **public/code name** for promotion (e.g. GIA, Evolve IA) and **positioning one-liner**.
- **Documentation Agent:** Document the decision in NAMING_AND_BRANDING §2; update IDENTITY_VALUES_EMOTIONS / ETHICS_AND_TRACEABILITY if messaging or positioning changes.
- **When ready for launch:** Define channels (web, SEO, social, ads), timeline, and promotion mode; Documentation Agent documents in NAMING_AND_BRANDING and MARKETING_UX_PO_SEO_ROLES.
- **SEO / digital sales:** JPO prioritises keywords and content strategy; Documentation Agent proposes content structure, meta, and copy placeholders (see [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md)).

### 1.3 Constraints (non-negotiable)

- **No AGI claims.** Product is an evolutive chatbot with learning and identity.
- **No manipulation.** Do not deceive; respect human autonomy and wellbeing (see ETHICS_AND_TRACEABILITY, IDENTITY_VALUES_EMOTIONS).

---

## 2. QA planning

### 2.1 Current state

| Area | Status | Reference |
|------|--------|-----------|
| **UT scope per module** | Defined (frontend, api-gateway, orchestrator, memory-engine, learning-engine, llm-runtime, deployment); how to run: `npm test`, `dotnet test`, `pytest` | [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §2 |
| **Integration / E2E** | IT1.1–IT1.3, IT2.1–IT2.4 defined; how to run (after docker-compose up or in CI) | QA_AND_TEST_PLAN §3 |
| **Traceability** | Tests ↔ User Stories and task IDs documented | QA_AND_TEST_PLAN §4 |
| **Functional test plan** | Chat, memory, feedback, admin, identity/values (O2.1/O2.2), prompt tuning (LE2.2/O2.3), deployment; pass/fail and steps | QA_AND_TEST_PLAN §6 |
| **O2.1, O2.2** | ✅ Done (identity and values in prompt) | IMPLEMENTER_ASSIGNMENTS §1 |
| **G2.3, F2.2** | ✅ Done (admin errors list) | IMPLEMENTER_ASSIGNMENTS §1 |
| **LE2.2** | ✅ Done (GET /rules, in-memory store) | IMPLEMENTER_ASSIGNMENTS §1 |
| **O2.3** | ✅ Done (orchestrator load rules, append to prompt, 2026-02-06) | IMPLEMENTER_ASSIGNMENTS §1 |
| **IT1.1–IT1.3** | ☐ Not started (stack ready — run or implement) | [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 |
| **IT2.1–IT2.4** | ☐ Not started (after O2.3) | IMPLEMENTER_ASSIGNMENTS §1 |

### 2.2 Next steps (order aligned with PROJECT_STATUS_REPORT §6)

1. **JPO / QA:** Run **IT1.1–IT1.3** (chat E2E, memory in chat, health) with stack up; mark Done in §1 when passed.
2. **QA / Implementer:** Implement or run **IT2.1–IT2.4** (feedback E2E, prompt tuning, admin, full stack) — O2.3 ✅.
3. **JPO assigns:** O2.4 (functional emotions), LE2.1 (training examples), or IT2.x — copy-paste in IMPLEMENTER_ASSIGNMENTS §3.
4. **Documentation Agent:** Keep QA_AND_TEST_PLAN in sync with new tests and acceptance criteria; update traceability when Implementer adds tests.

### 2.3 Who does what

| Role | Responsibility |
|------|----------------|
| **JPO** | Prioritise and assign test implementation (via IMPLEMENTER_ASSIGNMENTS / BACKLOG_DEMO_2_WEEKS). |
| **Implementer** | Implement UT/IT in module `tests/` or deployment/tests; reference Story/task ID in tests. |
| **Documentation Agent** | Propose tests and strategy in QA_AND_TEST_PLAN; document functional test plan; update traceability and this planning doc when tests or status change. |

---

## 3. Summary

- **Marketing:** God IA is the product name; public/code name and positioning to be decided with JPO. Documentation Agent documents decisions and keeps naming/branding and ethics in sync.
- **QA:** UT scope and IT list are defined; functional test plan covers chat, memory, feedback, admin, identity/values, prompt tuning, deployment. G2.3+F2.2, LE2.2, O2.3 ✅ Done. Next: run IT1.x (mark Done when passed), then IT2.x, O2.4, LE2.1. Use [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) with [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) and [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) for prioritisation and assignment.

---

## 4. References

- [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) — Product name, code name, promotion.
- [MARKETING_UX_PO_SEO_ROLES.md](MARKETING_UX_PO_SEO_ROLES.md) — Marketing, UX, PO, SEO, sales roles (JPO + Documentation Agent).
- [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) — Test strategy, UT/IT scope, functional test plan, traceability.
- [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) — Status, estimates, scope, blockers, recommended next steps.
- [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) — Task status and assignment prompts.
