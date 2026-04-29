# Architect — Review of Implementer Work and Indicaciones

**Date:** 6 February 2026  
**From:** Architect. **To:** Implementer (via Juan Carlos / JPO). **Purpose:** Review O2.1+O2.2 delivery, advance architecture tasks, and give clear instructions for corrections and next steps.

---

**Nota para Implementer (7 Feb 2026 — decisión JPO/ARQ):** **LoRA en pausa.** No iniciar L2.1, F2.3 ni M2.1 hasta que el JPO asigne. Prioridad: validar bien la demo (solo prompt tuning + modelo base). Cuando el JPO retome LoRA, asignará en este orden: L2.1 → F2.3 → M2.1. Ver IMPLEMENTER_ASSIGNMENTS §1 y §2 "JPO evaluation LE2.3 — LoRA paused for demo testing".

---

## 1. Review of Implementer work (O2.1, O2.2)

### 1.1 Orchestrator (O2.1 — identity in prompt)

| Criterion | Status | Notes |
|-----------|--------|-------|
| Load identity from Memory Engine | ✅ | `memory.get_identity()` at **request time** (no cache) — aligns with Architect recommendation. |
| Build system prompt with name, mission, tone, personality_traits | ✅ | `build_system_prompt(identity)` in main.py. |
| Prepend system prompt to history + user message | ✅ | `build_full_prompt()`; separator `---`; then conversation. |
| Graceful degradation | ✅ | `DEFAULT_IDENTITY` when GET /identity fails. |
| Contract | ✅ | MemoryClient.get_identity() calls GET {base}/identity; response shape matches API_CONTRACTS. |

### 1.2 Orchestrator (O2.2 — values in prompt)

| Criterion | Status | Notes |
|-----------|--------|-------|
| Fixed value rules in system prompt | ✅ | `FIXED_VALUE_RULES` (do not harm, do not manipulate, etc.) from IDENTITY_VALUES_EMOTIONS. |
| Optional post-filter on LLM output | ⚠️ | `_post_filter()` is present but **pass-through only**. See indicaciones below. |

### 1.3 Memory Engine (M1.2 — identity)

| Criterion | Status | Notes |
|-----------|--------|-------|
| GET /identity endpoint | ✅ | memory-engine/main.py; IdentityResponse (name, mission, tone, personality_traits, evolution_version). |
| IdentityStore (PostgreSQL) | ✅ | identity/store.py; schema, seed default row, get_identity(). |
| API_CONTRACTS alignment | ✅ | Response shape documented and implemented. |

### 1.4 Tests and docs

| Criterion | Status | Notes |
|-----------|--------|-------|
| Unit tests (identity + values in prompt) | ✅ | test_identity_and_values_prompt.py: build_system_prompt, build_full_prompt, chat with mocked Memory/LLM. |
| Orchestrator README | ✅ | "Implementation (O2.1, O2.2)" describes system prompt construction. |
| API_CONTRACTS | ✅ | GET /identity response schema already present. |

**Verdict:** O2.1 and O2.2 are **approved**. One optional improvement: add a minimal post-filter blocklist (see §2). After that, Implementer should report O2.1+O2.2 **Done** to the JPO and take the next assigned batch.

---

## 2. Indicaciones for the Implementer (from Architect designs)

### 2.1 Optional improvement (O2.2 — post-filter)

**Design (Architect):** The post-filter should be a **simple blocklist or regex** for obviously harmful phrases, documented so behaviour is traceable. No second model call for PMV.

**Indicación:**

- In `orchestrator/main.py`, inside `_post_filter(text)`:
  - Define a **small blocklist** of phrases (e.g. 3–5 placeholder strings that would never appear in normal output, or real harmful phrases you want to block for demo).
  - If the LLM output contains any blocklisted phrase (case-insensitive substring), return a **fixed safe message** (e.g. "I cannot produce that kind of content.") instead of the raw output.
  - If none match, return `text.strip()` as now.
- In `orchestrator/README.md`, under "Implementation (O2.1, O2.2)" or a new "Post-filter" subsection, add one sentence: "Post-filter: blocklist of phrases applied to LLM output; if match, response is replaced with a safe fallback. See _post_filter in main.py."

**Priority:** Optional for demo; can be done in the same batch as "report Done" or in the next batch. If the JPO prefers to move on, skip and leave _post_filter as pass-through.

### 2.2 Report and next batch

**Indicación:**

1. **Report to JPO:** After applying §2.1 (or skipping it), report: "O2.1 and O2.2 are Done. Orchestrator loads identity at request time, injects identity + fixed values into system prompt, and optionally post-filters LLM output. UT in place; README and API_CONTRACTS aligned."
2. **Next batch (assigned by JPO):** Per Architect and BACKLOG_DEMO_2_WEEKS, the next batches are:
   - **LE2.2 + O2.3** — Learning Engine stores prompt rules; Orchestrator loads and injects them into the system prompt (prompt tuning).
   - **G2.3 + F2.2** — API Gateway GET /admin/errors (or proxy to Memory); Frontend admin page with history, stats, and errors list.

Implementer should **not** start a new batch until the JPO assigns it (e.g. via JPO_ORDERS or IMPLEMENTER_ASSIGNMENTS). If the JPO asks "what next?", suggest LE2.2+O2.3 or G2.3+F2.2 as above.

### 2.3 Do not change

- **Module boundaries:** Do not move prompt-building logic into API Gateway or Memory.
- **Identity source:** Keep loading identity from Memory Engine (GET /identity); do not hardcode identity in Orchestrator except as fallback (DEFAULT_IDENTITY).
- **Contract:** Any change to request/response shapes must be reflected in API_CONTRACTS.md and relevant READMEs.

---

## 3. Architecture tasks advanced (by Architect)

The following updates were made to align docs with the current implementation and Architect design:

- **ARCHITECTURE.md**
  - **§4 Data flow:** Clarified that Orchestrator retrieves **identity at request time** and that a **post-filter** (blocklist/regex) is applied to LLM output. Added a short implementation note.
  - **§6 Demo simplifications:** Identity row clarified as "read by Orchestrator **at request time** (no cache for demo)". Added row for **Post-filter**: "Simple blocklist/regex in Orchestrator on LLM output; extend as needed."

No change to API_CONTRACTS or orchestrator code was required for this pass; GET /identity and chat request/response were already correct.

---

## 4. Summary for Implementer (copy-paste)

**Review:** O2.1 and O2.2 are **approved**. Identity is loaded at request time; system prompt includes identity and fixed values; UT and README are in place.

**Optional:** Add a minimal blocklist in `_post_filter()` in orchestrator/main.py and document it in orchestrator/README.md (see §2.1). Otherwise leave as pass-through.

**Mandatory:** Report O2.1+O2.2 **Done** to the JPO. Wait for JPO to assign the next batch (recommended: LE2.2+O2.3 or G2.3+F2.2). Do not change module boundaries or identity source.

---

## 5. Update (Architect 6 Feb 2026 — O2.3 and next batches)

- **O2.3 (prompt tuning):** Done (IMPLEMENTER_ASSIGNMENTS §1, 2026-02-06). Orchestrator loading rules from Learning Engine (GET /rules) and appending them to the system prompt (`learning_client.get_prompt_rules()`, `build_system_prompt(..., prompt_rules=...)`). Architecture doc has §4.2 “Prompt tuning flow”. ARCHITECTURE §4.2 documents the flow.
- **Current batch (JPO assigned):** **O2.4** (functional emotions). Implementer works on O2.4 per IMPLEMENTER_ASSIGNMENTS and TEAM_TASKS_CURRENT §2.1. After O2.4, JPO assigns next (e.g. IT1.1–IT1.3 run/mark Done, LE2.1, IT2.x). Do not change module boundaries or identity source. Architect will add ARCHITECTURE §4.3 “Functional emotions” when O2.4 is delivered.

---

## 6. Demo value: learning-from-error demo (DX.1–DX.3)

The **demo narrative** (make it fail → user says it’s wrong → it acknowledges → it learns → it doesn’t forget → it generalizes) is documented in **[DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md)**. Use that doc for the intended flow and presenter script.

**Backlog tasks for the Implementer** that implement the visible value:

- **DX.1** — After the user sends negative feedback (👎), show an **acknowledgment** (e.g. “Thanks. I’ve registered that my answer was improvable. I will learn from this.”). Implement in frontend (toast/message after POST /feedback 200) or via a message returned by the backend and displayed in the UI.
- **DX.2** — **Admin evolution panel:** In admin, show “evolution” or “learning applied” (rules added from feedback and/or “applied to N answers”). Requires learning-engine or gateway to expose recent rules or a summary (see BACKLOG_DEMO_2_WEEKS §3.8).
- **DX.3** — (Optional) **Learning-engine:** When processing 👎, store error signature (problem_signature, mistake, correction, learned) and expose for admin (e.g. GET /admin/errors or new endpoint includes “learned correction”).

These tasks are in BACKLOG_DEMO_2_WEEKS §1.2 and §3.8. Implement in order: DX.1 → DX.2 → DX.3 (DX.3 optional for PMV).

**Pragmatic note (from Architect design review):** For the evolution panel (DX.2) to show “learning applied”, there must be rules to display. If **LE2.1** (automatic rule from 👎) is not implemented yet, the demo can still work by adding 1–2 rules manually (e.g. POST /rules or script) and showing that the next answer and the evolution panel reflect them. See [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §1.2 and §4.2.

---

## 7. Post-delivery update (Architect 7 Feb 2026 — DX.1–DX.3, D2.2)

- **DX.1, DX.2, DX.3** and **D2.2** are **Done** (JPO evaluation in IMPLEMENTER_ASSIGNMENTS §1–§2). No corrections required from Architect; implementation matches ARCHITECTURE and API_CONTRACTS.
- **ARCHITECTURE** §4.4 “Admin evolution and error-memory flow” added; **DEPENDENCIES_MATRIX** updated (api-gateway depends on learning-engine for admin evolution/learning-errors).
- **Implementer:** No batch currently assigned. **LoRA track (L2.1, F2.3, M2.1) is on hold** — JPO decision (2026-02-07): priority is testing the demo (prompt tuning only) before introducing adapter load/rollback. Do not start L2.1, F2.3, or M2.1 until JPO assigns. When the demo is validated, JPO may assign L2.1 → F2.3 → M2.1. See IMPLEMENTER_ASSIGNMENTS §2 "JPO evaluation LE2.3 — LoRA paused for demo testing".

— **Architect (EvolveChat)**

---

## 8. Twin IA — ARQ decisions and product bar (2026-04-24)

**Context:** `TEAM_CONTEXT_FOR_COORDINATION.md` §6.2 asked whether to keep `twin_reward_v1` minimal or adopt the richer bounded formula from `FUNCIONAL_TWIN_IA_CORE.md` §10.2 for the demo window.

### 8.1 Architectural decisions (locked for this cycle)

| Topic | Decision |
|-------|----------|
| **Reward formula** | Keep **`twin_reward_v1`** as the **only** implemented formula until sign-off of Twin Core + a concrete learning-engine consumer that needs separate terms. |
| **Richer blend (§10.2)** | **Defer** to **`twin_reward_v2`** (new id + docs + tests). Do not retrofit v1 to match the weighted example mid-cycle. |
| **Versioning** | Persist `reward_formula_id` on every event. **Never** change the meaning of an existing id for rows already stored. New weights/inputs → new id + contract update. |
| **Positioning** | Reward is an **audit / future-training** signal, not the main demo story. Lead with **consent, deterministic ingest, procedural quality**, and IT7 evidence. |

### 8.2 Indicaciones — maximize Twin IA product quality

1. **Execution order:** Follow `BACKLOG_DEMO_2_WEEKS.md` §3.11 order (`TCI.1` → … → `TCI.7` last before `TCI.10`). Do not rush reward polish ahead of idempotency, ingest taxonomy, and procedural determinism.
2. **learning-engine (TCI.7):** When consuming work events for any offline or batch path, **filter or group by `reward_formula_id`** so mixed cohorts do not corrupt training assumptions. Until v2 exists, assume **`twin_reward_v1`** only.
3. **memory-engine:** Keep `_score_reward` deterministic, bounded, and covered by `UT7.2` / twin tests. If you add fields to the payload that should affect score in v2, **do not** change v1 — document and schedule v2.
4. **Admin / gateway:** If work events are shown in admin, exposing **`reward_formula_id`** (and optionally `reward_score`) improves transparency for operators and QA; keep compact.
5. **TCI.10:** When closing the wave, ensure `API_CONTRACTS.md`, `MEMORY_MODEL.md`, and `FUNCIONAL_TWIN_IA_CORE.md` §10 stay aligned with the table above.

**Verdict:** Current Implementer direction on minimal v1 is **approved**. Extend to v2 only with JPO scope approval and a clear consumer (e.g. LoRA example builder reading explicit feedback / stability terms separately).

— **Architect (EvolveChat), 2026-04-24**
