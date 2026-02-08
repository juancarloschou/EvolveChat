# JPO → Architect (ARQ): Prompt for Demo Alignment (Design Only)

**From:** JPO  
**To:** Architect (ARQ)  
**Purpose:** Ask the Architect to work on **the same objective as the Doc/QA demo task** — i.e. that the demo **demonstrates value and that God learns** — but **from the design/architecture side only**. ARQ does **not** run the demo, execute the script, or take over QA; that stays with the Documentation Agent.

**Use:** Copy the prompt below (including the @ mentions) into a new chat and address it to the Architect.

---

## Copy-paste prompt (JPO → Architect)

```
You are the Architect (ARQ) for EvolveChat. The JPO assigns you the following task.

**Task: Support the demo objective (demonstrate value, show that God learns) from architecture and design — without stepping on Doc/QA.**

**Objective (shared with Doc/QA):** The demo at http://localhost:3000 must clearly show learning from error (first answer → 👎 → acknowledgment → same question → better answer; Admin evolution panel). **Your remit:** Ensure the **architecture and risk docs** support this narrative and are coherent with the demo flow. **You do not:** run the demo, execute DEMO_SCRIPT_MESSAGES, or perform QA validation; that is the Documentation Agent's job.

**What to do (design/docs only):**
1. **ARCHITECTURE.md** — Confirm that §4 (data flow) and the cognitive/learning description explicitly reflect the "learning from error" demo flow (feedback → Learning Engine → rules → orchestrator injects rules in prompt → next answer improved). If anything is missing or vague, add a short subsection or sentence so a reader sees how the demo narrative maps to the architecture.
2. **ARCHITECT_DESIGN_REVIEW_AND_RISKS.md** — Ensure §2.2 ("Demo script depends on LLM behaviour") and §6.1 are up to date with DEMO_SCRIPT_MESSAGES and DEMO_FLOW_VALUE (e.g. reference to concrete demo messages doc, model recommendation). Note any design-level risk that could affect the demo (e.g. evolution panel empty if no rules) and that mitigation is documented.
3. **ARCHITECT_TO_JPO_MESSAGE.md** — Update with: (a) demo readiness from an architecture perspective (flows for chat, feedback, rules, evolution panel are documented and aligned with code); (b) any design recommendation for the JPO (e.g. "ensure evolution panel has data before presenting"); (c) reference to DEMO_FLOW_VALUE and DEMO_SCRIPT_MESSAGES so JPO knows where the narrative and script live. Do not duplicate Doc/QA's test results; only design status and recommendations.
4. **Coherence check** — Ensure DEMO_FLOW_VALUE.md (§2.2 backend flow, §2.3 cognitive layer) matches ARCHITECTURE §4 and LEARNING_AND_LORA (prompt tuning vs LoRA). If you find a mismatch, fix ARCHITECTURE or add a short note in ARCHITECT_DESIGN_REVIEW_AND_RISKS; do not rewrite DEMO_FLOW_VALUE or DEMO_SCRIPT_MESSAGES (those are owned by JPO/Doc).
5. **Coordination** — Do not run the demo or add QA test cases. If you spot something that should be tested (e.g. "orchestrator must load rules on every request"), note it in ARCHITECT_TO_JPO_MESSAGE for Doc/QA or JPO to pick up; do not implement tests yourself.

**Relevant docs (read and use):**
- ARCHITECTURE.md — data flow §4, identity/values/prompt tuning; align with demo narrative.
- ARCHITECT_DESIGN_REVIEW_AND_RISKS.md — §2.2, §6.1; demo risks and mitigation.
- DEMO_FLOW_VALUE.md — backend flow §2.2, cognitive layer §2.3; must match ARCHITECTURE.
- DEMO_SCRIPT_MESSAGES.md — what the demo script is; reference from risk doc and ARCHITECT_TO_JPO.
- LEARNING_AND_LORA.md — prompt tuning vs LoRA; validation/rollback.
- ARCHITECT_TO_JPO_MESSAGE.md — your output: demo-ready from design side, recommendations.
- ARCHITECT_ROLE.md — your remit (no app code; no QA execution).
- PROJECT_STATUS_REPORT.md, IMPLEMENTER_ASSIGNMENTS.md §1 — current status (demo ready, optional LE2.3 etc.).

Report back to the JPO: (1) changes made to ARCHITECTURE, ARCHITECT_DESIGN_REVIEW_AND_RISKS, ARCHITECT_TO_JPO_MESSAGE; (2) any design recommendation for the demo (e.g. prerequisites, risks to mention to presenters); (3) anything you left for Doc/QA or Implementer without doing it yourself.
```

**@ mentions (attach these when you paste the prompt):**

```
@docs/ARCHITECTURE.md @docs/ARCHITECT_DESIGN_REVIEW_AND_RISKS.md @docs/DEMO_FLOW_VALUE.md @docs/DEMO_SCRIPT_MESSAGES.md @docs/LEARNING_AND_LORA.md @docs/ARCHITECT_TO_JPO_MESSAGE.md @docs/ARCHITECT_ROLE.md @docs/PROJECT_STATUS_REPORT.md @docs/IMPLEMENTER_ASSIGNMENTS.md @docs/DESIGN_PRINCIPLES.md @PROJECT_INSTRUCTIONS.md
```

---

## Short version (if needed)

```
You are the Architect (ARQ) for EvolveChat. JPO assigns: **Support the demo objective (value, God learns) from design only — do not run the demo or do QA** (that is Doc/QA).

Do: (1) ARCHITECTURE §4 — ensure "learning from error" flow (feedback → rules → prompt) is explicit. (2) ARCHITECT_DESIGN_REVIEW_AND_RISKS §2.2/§6.1 — align with DEMO_SCRIPT_MESSAGES and DEMO_FLOW_VALUE; model recommendation and evolution-panel risk. (3) ARCHITECT_TO_JPO_MESSAGE — demo readiness (design view), recommendations, refs to DEMO_FLOW_VALUE and DEMO_SCRIPT_MESSAGES. (4) Coherence: DEMO_FLOW_VALUE §2.2/§2.3 vs ARCHITECTURE and LEARNING_AND_LORA. Do not run the demo or write QA tests; note any test idea for Doc/QA in ARCHITECT_TO_JPO_MESSAGE.

Report to JPO: doc changes, design recommendations for demo, items left for Doc/QA or Implementer.
```

**@ docs:** `@docs/ARCHITECTURE.md @docs/ARCHITECT_DESIGN_REVIEW_AND_RISKS.md @docs/DEMO_FLOW_VALUE.md @docs/DEMO_SCRIPT_MESSAGES.md @docs/ARCHITECT_TO_JPO_MESSAGE.md @docs/ARCHITECT_ROLE.md @docs/LEARNING_AND_LORA.md`
