# Architect — Design Review, Pragmatism, and Risks

**Date:** 6 February 2026  
**From:** Architect (ARQ). **To:** JPO, Implementer, Documentation Agent.  
**Purpose:** (1) Review design for pragmatism and viability; (2) Identify main problems and risks; (3) Propose changes and instructions for the team.

---

## 1. Design review: making it more pragmatic and viable

### 1.1 What is already pragmatic

- **Demo-first scope:** ARCHITECTURE §6 and BACKLOG clearly separate “demo shortcuts” (Ollama, no auth, prompt tuning first) from full vision. No over-engineering for PMV.
- **Single source of truth:** docs/ (ARCHITECTURE, API_CONTRACTS, BACKLOG_DEMO_2_WEEKS) are the contract; DESIGN_PRINCIPLES and ETHICS are explicit.
- **Graceful degradation:** Identity, Memory, Learning Engine failures are documented; orchestrator continues with defaults.
- **Module boundaries:** Gateway = routing; Orchestrator = prompt + LLM + Memory/Learning calls; no business logic in Gateway. Clear and maintainable.
- **Demo value narrative:** DEMO_FLOW_VALUE.md and DX.1–DX.3 focus the team on observable “learning from error” instead of vague “AI”.

### 1.2 Improvements for pragmatism and viability

| Area | Current | Improvement (pragmatic) |
|------|---------|------------------------|
| **Cognitive diagram vs reality** | §2 shows Perception, Belief System, Metacognition, etc. as if they were implemented. | **Clarify in ARCHITECTURE §2** that this is the **target cognitive model** (science-aligned); for PMV only **identity, values, prompt rules, post-filter** are implemented. Add one sentence: “Current implementation implements a subset: identity, values, prompt rules, and post-filter; the rest are roadmap.” |
| **Feedback → Learning loop** | ARCHITECTURE §4 says “Feedback → Orchestrator → Learning Engine (log error, generate example)”. LE2.1 (generate example from 👎) is **not started**. | **Make the demo path explicit:** For the demo to show “learning”, either (a) **LE2.1** is implemented (feedback triggers rule/example generation), or (b) **manual rule entry** is documented as the demo shortcut (e.g. admin or POST /rules adds a rule after 👎). Document which path the 2-week demo uses. |
| **Auth in diagram** | External diagram shows “Auth & Identity Service”; §6 says “Single API key or no auth”. | **Clarify:** In §1 or §6 add: “Auth: not required for demo (no auth or single API key); Auth service in diagram is for future production.” Avoids confusion. |
| **IT1.x / IT2.x not run** | IT1.1–IT1.3 are implemented but “Not started” in status; they are never run with the stack. | **Pragmatic fix:** JPO assigns **one batch: “Run IT1.1–IT1.3 with stack and report”**. If they pass → mark Done. If they fail → fix before adding more features. Reduces risk of demo day failures. |
| **Demo value tasks order** | DX.1, DX.2, DX.3 depend on O2.3, F2.2, LE2.2 (done). But **visible learning** also needs a rule to exist after 👎. | **Instruction:** Implement **DX.1** first (acknowledgment). For **DX.2** (evolution panel), ensure at least one of: (i) LE2.1 creates a rule from 👎, or (ii) GET /rules is populated by manual/script for demo. Otherwise the “evolution” panel has nothing to show. |

### 1.3 What not to change (viability)

- **Do not** add real-time LoRA, multi-agent, or TaskState for the 2-week demo; ARCHITECTURE §8 (post-PMV) is the right place.
- **Do not** move identity or prompt building into the Gateway; keep a single cognitive entry point (Orchestrator).
- **Do not** introduce new modules; current split (frontend, gateway, orchestrator, memory, learning, llm-runtime, deployment) is enough.

---

## 2. Main problems and risks of the EvolveChat project

### 2.1 High impact

| Risk / problem | Description | Mitigation |
|----------------|-------------|------------|
| **Learning loop incomplete for demo** | User clicks 👎 → feedback is stored (M1.3) and admin sees errors (G2.3, F2.2). But **no automatic rule generation** from 👎 yet (LE2.1 not started). So “ask again → better answer” may not happen unless rules are added manually. | **Option A:** Implement LE2.1 (minimal: on 👎, Learning Engine creates one rule from message/comment and stores it; Orchestrator already loads rules). **Option B:** Document “demo mode”: add 1–2 rules manually via POST /rules or admin before demo; then show that rules are in the prompt and improvement is visible. JPO to decide. |
| **Integration tests never validated** | IT1.1–IT1.3 exist in code but status is “Not started”; IT2.x not implemented. If the stack is never tested E2E, demo day can fail (e.g. wrong URLs, missing env, broken chain). | JPO assigns “Run IT1.1–IT1.3 with docker-compose; report pass/fail”. If fail, fix before O2.4 or DX.x. Add IT2.1–IT2.4 before or right after demo-value tasks. |
| **Single Implementer / single point of failure** | All implementation flows through one Implementer and JPO assignment. If context is lost or priorities shift, tasks (IT2.x, LE2.1, DX.1–DX.3) can slip. | Keep IMPLEMENTER_ASSIGNMENTS §1 as single status; PROJECT_STATUS_REPORT as single report. JPO assigns one batch at a time and waits for “Done” before next. |

### 2.2 Medium impact

| Risk / problem | Description | Mitigation |
|----------------|-------------|------------|
| **Ollama / LLM dependency** | Demo assumes Ollama (or compatible) running; if host has no GPU or wrong model, chat fails. | Document in GETTING_STARTED or RUN_TESTS_FOR_QA: “Ollama required; install and pull model X; OLLAMA_BASE_URL for Docker.” Optional: mock LLM in CI so tests don’t depend on GPU. |
| **Documentation drift** | Many docs (BACKLOG, AGENT_TASKS, ROADMAP, TEAM_TASKS, PROJECT_STATUS_REPORT) can get out of sync with IMPLEMENTER_ASSIGNMENTS §1. | Documentation Agent’s checklist: “§1 of IMPLEMENTER_ASSIGNMENTS is source of truth; align PROJECT_STATUS_REPORT, TEAM_TASKS_CURRENT, and BACKLOG status with §1.” |
| **Demo script depends on LLM behaviour** | “Ask again → better answer” depends on the model actually following the injected rules. Weak models might ignore system rules. | For demo: use a model that respects system prompt (e.g. **Llama 3.2**, **Mistral** (see [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md)); narrative and flow in [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) §2.1–§2.3; concrete messages in DEMO_SCRIPT_MESSAGES.md; troubleshooting §4.1). In docs, add one line: “Demo assumes a model that follows system instructions; if not, try model X or Y.” |

### 2.3 Lower impact

| Risk / problem | Description | Mitigation |
|----------------|-------------|------------|
| **LE2.2 rules are in-memory** | If Learning Engine restarts, rules are lost (unless persisted in LE2.2). | For demo, acceptable. For next iteration: persist rules (e.g. SQL or file); document in backlog. |
| **No formal API spec** | API_CONTRACTS is prose + examples; no OpenAPI YAML in repo. | Acceptable for PMV. Add “OpenAPI/spec in gateway and orchestrator” as future task if needed. |
| **Post-filter is pass-through** | ARCHITECT_INDICACIONES mentioned optional blocklist in _post_filter; may still be pass-through. | Low risk for demo. Optional: add 2–3 blocklist phrases before demo for safety narrative. |

### 2.4 LoRA and model quality (optional work LE2.3, L2.1, F2.3)

| Risk / problem | Description | Mitigation |
|----------------|-------------|------------|
| **LoRA adapter can degrade God's output** | A trained adapter may overfit to bad or noisy examples, or drift from identity/values, so answers get worse (e.g. less coherent, off-tone, or regressions on unrelated topics). | **Designed mitigation ([LEARNING_AND_LORA](LEARNING_AND_LORA.md)):** (1) **Evaluation:** Compare new adapter vs previous (or base) on a small test set before deploy. (2) **Rollback if worse:** Do not deploy (or revert) when evaluation shows degradation. (3) **Base model remains default:** LoRA is optional; inference can run without adapter (L2.1 load/list/rollback). (4) **Safety:** No learning from clearly harmful content; values/guardrails in prompt unchanged. Ensure LE2.3/L2.1 implement validation step and rollback path; document in LEARNING_AND_LORA and runbook. |

---

## 3. Changes to documentation (Architect will apply)

- **ARCHITECTURE.md**
  - **§2 (Cognitive Core):** Add one sentence after the diagram: “Current PMV implements a subset: identity, values, prompt rules (from Learning Engine), and post-filter; Perception, Belief System, Metacognition, etc. are roadmap (see §8).”
  - **§1 or §6:** Add: “Auth: not required for demo (no auth or single API key); Auth & Identity Service in the diagram is for future production.”
  - **§4 (Data flow):** Add one sentence: “For automatic learning from 👎, LE2.1 (training example / rule generation) must be implemented or rules added manually for the demo.”
- **BACKLOG_DEMO_2_WEEKS or DEMO_FLOW_VALUE:** In “Implementation alignment” or §1.2, add: “For the demo to show improvement after 👎, ensure rules are created (LE2.1) or added manually before/during demo.”
- **PROJECT_STATUS_REPORT / ARCHITECT_TO_JPO_MESSAGE:** Include reference to this document and to “learning loop (LE2.1 vs manual rules)” as a decision for JPO.

---

## 4. Instructions for the team

### 4.1 For JPO

1. **Decide learning path for demo:** Either assign **LE2.1** (automatic rule from 👎) so the loop is real, or document **manual rule** as the demo shortcut and ensure someone adds a rule (e.g. via POST /rules or script) before presenting.
2. **Assign “Run IT1.1–IT1.3”** as a batch: run integration tests with the stack up; if they pass, mark IT1.1–IT1.3 Done in IMPLEMENTER_ASSIGNMENTS §1; if they fail, assign fixes before new features.
3. **Priority after O2.4:** Consider **IT2.1–IT2.4** (or at least IT2.1, IT2.2) before or in parallel with DX.1–DX.2, so the feedback and prompt-tuning paths are validated.
4. **Demo value:** When assigning DX.1–DX.3, ensure DX.2 (evolution panel) has data to show (rules from LE2.1 or manual); otherwise the panel is empty and the “killer” moment is lost.

### 4.2 For Implementer

1. **Use DEMO_FLOW_VALUE.md** for the intended demo flow; implement **DX.1** (acknowledgment after 👎) first, then **DX.2** (evolution panel), then **DX.3** (optional).
2. **Do not** rely on “improved answer” without rules: if LE2.1 is not implemented, the demo can still work by adding 1–2 rules manually and showing that the next answer reflects them (and that the evolution panel shows those rules).
3. **Integration tests:** When implementing IT2.x, use deployment/tests/ and the same pattern as IT1.x; document how to run them (see RUN_TESTS_FOR_QA.md).

### 4.3 For Documentation Agent (QA)

1. **Single source of truth:** Keep PROJECT_STATUS_REPORT and TEAM_TASKS_CURRENT aligned with IMPLEMENTER_ASSIGNMENTS §1 (task status). When status changes, update §1 first, then the others.
2. **Test reporting:** When running tests (RUN_TESTS_FOR_QA.md), report pass/fail per module and for IT1.x if the stack is up; JPO uses this to mark IT1.1–IT1.3 Done.
3. **Risks:** Add a short “Risks” subsection in PROJECT_STATUS_REPORT §5 pointing to this document (ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) for the Architect’s risk list.

---

## 5. Summary

| Topic | Action |
|-------|--------|
| **Design pragmatism** | Clarify cognitive diagram (roadmap vs implemented); clarify auth and feedback→learning path in ARCHITECTURE. |
| **Main risks** | (1) Learning loop incomplete without LE2.1 or manual rules; (2) IT1.x/IT2.x not validated; (3) single Implementer. |
| **JPO** | Decide LE2.1 vs manual rules for demo; assign “Run IT1.x”; consider IT2.x before DX.2. |
| **Implementer** | DX.1 → DX.2 → DX.3; if no LE2.1, demo with manual rules; implement/run IT2.x as assigned. |
| **QA** | Align docs with §1; report test results; reference this risks doc in PROJECT_STATUS_REPORT. |

---

## 6. Risk mitigation status and alignment with strategic analysis

*This section compares the project’s risk coverage with an external strategic risk analysis (expectations vs reality, learning approach, identity/moral formalization, memory growth, legal/ethical, complexity, LLM dependency, demo impact). It answers: “How are we doing on mitigation?”*

### 6.1 Status of risks already in this document (§2)

| Risk (§2) | Mitigation status | Notes |
|-----------|-------------------|--------|
| **Learning loop incomplete** | **Mitigated** | LE2.1 ✅ Done. DX.1, DX.2, DX.3 ✅ Done. Rules from LE2.1 or manual feed evolution panel. **Design risk (evolution panel empty):** If no rules exist, panel and “better answer” are empty. **Mitigation:** Ensure at least one rule before presenting (give 👎 once so LE2.1 creates one, or add manually per [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) §1 Prerequisites and [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) §6). |
| **Integration tests not validated** | **In progress** | IT1.x/IT2.x code in place; run partially blocked by Ollama on host. Gateway→orchestrator and learning-engine 5002 fixed (ARQ). When Ollama runs, re-run ITs → JPO marks Done. |
| **Single Implementer / single point of failure** | **Mitigated (process)** | IMPLEMENTER_ASSIGNMENTS §1 = single status; JPO assigns one batch at a time; PROJECT_STATUS_REPORT = single report. |
| **Ollama / LLM dependency** | **Documented** | GETTING_STARTED / RUN_TESTS_FOR_QA: Ollama on host; OLLAMA_BASE_URL for Docker. Not a code blocker. |
| **Documentation drift** | **Mitigated (checklist)** | Documentation Agent aligns PROJECT_STATUS_REPORT and TEAM_TASKS_CURRENT with §1; RUN_TESTS_FOR_QA for test reporting. |
| **Demo script depends on LLM behaviour** | **Documented** | Use **Llama 3.2** or **Mistral** (see [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) §1, §4.1). **Concrete messages to type:** DEMO_SCRIPT_MESSAGES.md. **Flow and narrative:** [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) §2.1–§2.3. **Architecture mapping:** ARCHITECTURE §4.5 (demo flow). |
| **LE2.2 rules in-memory** | **Accepted for demo** | For next iteration: persist rules (backlog). |
| **No formal API spec / Post-filter pass-through** | **Accepted for PMV** | Low impact; optional improvements in backlog. |
| **LoRA adapter degrades output (§2.4)** | **Mitigation designed** | LEARNING_AND_LORA: evaluate new adapter vs previous/base; rollback if worse; base model default. Ensure LE2.3/L2.1 implement validation and rollback; doc in runbook. |

### 6.2 Mapping: external strategic analysis → project coverage

An external analysis highlighted eight strategic risks. Below: how each is covered (or not) in the current design and docs.

| # | External risk | Project coverage | Gap / action |
|---|----------------|------------------|--------------|
| **1** | **Expectations vs reality** (learning “real” vs functional) | **Covered.** ARCHITECTURE §2 and §4: PMV = identity, values, prompt rules, post-filter; “Perception, Belief, Metacognition = roadmap”. DEMO_FLOW_VALUE §2.3: “For PMV, learning is applied via prompt rules; LoRA offline (later).” DESIGN_PRINCIPLES §5: no AGI claims; values fixed. | None. Keep reinforcing in docs and demo narrative. |
| **2** | **Learning by experience** (no weight updates in PMV) | **Covered.** LEARNING_AND_LORA: LoRA optional, offline. ARCHITECTURE §4: feedback → rules/examples, not live retraining. No “modify weights” in demo scope. | None. |
| **3** | **Identity, moral, values** (formalize as engineering) | **Partially covered.** Identity = DB (name, mission, tone, personality_traits); IDENTITY_VALUES_EMOTIONS; values in prompt. ETHICS = principles + guardrails. No explicit “moral = scoring / penalty” formalization. | **Optional:** Document in ARCHITECTURE or BRAIN that “moral/values = explicit weights + reward/penalty” for future evolution. Not blocking PMV. |
| **4** | **Memory unbounded** (growth, noise, drift) | **Partial.** MEMORY_MODEL defines episodic/semantic/identity/vector; ARCHITECTURE has graceful degradation. No explicit **expiry, pruning, or relevance scoring** in current backlog. | **Gap.** Add to backlog (post-PMV): memory expiry, hierarchy (STM/LTM), or relevance scoring. Note in ARCHITECT_DESIGN_REVIEW_AND_RISKS as future risk. |
| **5** | **Legal / ethical** (GDPR, claims, responsibility) | **Covered.** ETHICS_AND_TRACEABILITY §2: no AGI/consciousness claims; §3–4: guardrails, traceability, learning logs. MESSAGE_QA_MARKETING_ETHICS_INDICATIONS: do not publish AGI claims. | **Optional:** Explicit GDPR/data retention sentence when storing feedback/conversations (e.g. in ETHICS or deployment docs). |
| **6** | **Complexity for PMV** | **Covered.** BACKLOG_DEMO_2_WEEKS and ARCHITECTURE §6: demo shortcuts; no LoRA/multi-agent in 2-week demo. DEMO_FLOW_VALUE narrows to “learning from error” visible. | None. |
| **7** | **Dependence on base model** | **Covered.** ARCHITECTURE and DEMO_FLOW_VALUE: “LLM = generator; system = orchestrator + memory + identity + rules.” DESIGN_PRINCIPLES §5: values fixed, not trainable from user content. | None. |
| **8** | **Demo “doesn’t feel alive”** | **Addressed by design.** DEMO_FLOW_VALUE: error → feedback → acknowledgment (DX.1) → improved answer → evolution panel (DX.2). DX.1 ✅; DX.2 in progress. Explicit “before/after” and admin panel. | Ensure DX.2 has data (rules from LE2.1 or manual) so panel is not empty. |

### 6.3 Summary for JPO / ARQ

- **Well covered:** Expectations vs reality (no weight training in PMV), learning via rules not weights, identity/values in prompt and DB, no AGI claims, complexity bounded, LLM-as-generator, demo script (DX.1 done, DX.2 in progress).
- **Partially covered:** Identity/moral as explicit “scoring” (optional doc); memory growth (no expiry/pruning yet — backlog for post-PMV).
- **Action:** (1) Keep PROJECT_STATUS_REPORT §5 pointing here for full risk list. (2) When updating backlog, add “memory expiry / relevance or hierarchy” as post-PMV risk. (3) For demo, ensure evolution panel has data (LE2.1 or manual rules).

- **Coherence (Architect check):** DEMO_FLOW_VALUE §2.2–§2.3 matches ARCHITECTURE §4 and §4.5 (demo flow). LEARNING_AND_LORA (prompt tuning vs LoRA offline) matches DEMO_FLOW_VALUE §2.3. No edits to DEMO_FLOW_VALUE or DEMO_SCRIPT_MESSAGES (JPO/Doc owned).

— **Architect (EvolveChat)**
