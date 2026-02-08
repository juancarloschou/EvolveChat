# JPO → Documentation Agent (QA): Prompt for Demo Work and Testing

**From:** JPO  
**To:** Documentation Agent (Doc/QA)  
**Purpose:** Assign work to **run and test the DEMO** with the objective of **demonstrating value and showing that God learns** from feedback. The Doc Agent should execute the demo script, verify the learning flow, and report or document any gaps.

**Use:** Copy the prompt below (including the @ mentions) into a new chat and address it to the Documentation Agent.

---

## Copy-paste prompt (JPO → Doc Agent)

```
You are the Documentation Agent (QA) for EvolveChat. The JPO assigns you the following task.

**Task: Work on and test the DEMO to demonstrate value and prove that God learns.**

**Objective:** Run the live demo at http://localhost:3000 following the script in DEMO_SCRIPT_MESSAGES.md. Verify that:
1. The core "learning from error" flow works: first message → weak answer → user clicks 👎 → acknowledgment appears → same question again → **noticeably better** second answer.
2. The Admin panel (Evolution / Learning applied, Error memory) shows rules and/or error→correction learned.
3. Optionally: persistence (new session, same question still improved) and generalization (different question, same principle).

**What to do:**
- Follow the prerequisites in DEMO_SCRIPT_MESSAGES.md (stack up, Ollama on host, at least one rule from feedback or manual).
- Execute the core demo steps (§2) and optionally §3–§4. Use the exact example messages given there.
- Note any failures (e.g. no acknowledgment, no improvement on second ask, empty evolution panel), and whether they match known risks (ARCHITECT_DESIGN_REVIEW_AND_RISKS §2.2: "Demo script depends on LLM behaviour" — use Llama 3.2 or Mistral).
- If you find gaps: propose updates to DEMO_SCRIPT_MESSAGES.md (e.g. clearer prerequisites, alternative messages, troubleshooting) or to QA_AND_TEST_PLAN (e.g. a "demo validation" checklist or manual test case). If the demo flow is blocked by a bug, report it clearly for the JPO/Implementer.
- Keep PROJECT_STATUS_REPORT and TEAM_TASKS_CURRENT aligned with IMPLEMENTER_ASSIGNMENTS §1 per your checklist; if demo validation becomes a recurring QA task, document it in DOCUMENTATION_AGENT_ROLE or QA_AND_TEST_PLAN.

**Relevant docs (read and use):**
- DEMO_SCRIPT_MESSAGES.md — concrete messages to type; prerequisites; optional persistence/generalization/values.
- DEMO_FLOW_VALUE.md — full demo flow, backend, what we prove, narrative.
- DEMO_PATH.md — implementation context (phases).
- ARCHITECT_DESIGN_REVIEW_AND_RISKS.md — risks §2.2 (LLM behaviour), §6.1 (mitigation status); ensure evolution panel has data.
- LEARNING_AND_LORA.md — prompt tuning vs LoRA; validation/rollback for adapters.
- deployment/README.md — how to run the stack ("Demo in one command"), troubleshooting 502.
- GETTING_STARTED.md — demo readiness, §5 run full stack.
- QA_AND_TEST_PLAN.md — test strategy; add or reference a "demo validation" pass if needed.
- DOCUMENTATION_AGENT_ROLE.md — your role and checklist.
- IMPLEMENTER_ASSIGNMENTS.md §1 — current task status (demo is ready; optional LE2.3 etc.).

Report back to the JPO: (1) whether the demo passed or failed on each step, (2) any doc updates you made or recommend, (3) any blockers or bugs for the Implementer.
```

**@ mentions (attach these when you paste the prompt):**

```
@docs/DEMO_SCRIPT_MESSAGES.md @docs/DEMO_FLOW_VALUE.md @docs/DEMO_PATH.md @docs/ARCHITECT_DESIGN_REVIEW_AND_RISKS.md @docs/LEARNING_AND_LORA.md @deployment/README.md @docs/GETTING_STARTED.md @docs/QA_AND_TEST_PLAN.md @docs/DOCUMENTATION_AGENT_ROLE.md @docs/IMPLEMENTER_ASSIGNMENTS.md @docs/PROJECT_STATUS_REPORT.md @docs/TEAM_TASKS_CURRENT.md
```

---

## Short version (if character limit)

```
You are the Documentation Agent (QA) for EvolveChat. JPO assigns: **Run and test the DEMO** to demonstrate value and that God learns.

Do: (1) Follow docs/DEMO_SCRIPT_MESSAGES.md — run stack, Ollama, then execute core steps (first message → 👎 → acknowledgment → same question → better answer; Admin evolution panel). (2) Note pass/fail per step; if LLM does not improve, see ARCHITECT_DESIGN_REVIEW_AND_RISKS §2.2 (use Llama/Mistral). (3) Propose updates to DEMO_SCRIPT_MESSAGES or QA_AND_TEST_PLAN if you find gaps; report bugs to JPO/Implementer. (4) Keep PROJECT_STATUS_REPORT aligned with §1.

Report to JPO: demo result per step, doc changes or recommendations, blockers.
```

**@ docs:** `@docs/DEMO_SCRIPT_MESSAGES.md @docs/DEMO_FLOW_VALUE.md @docs/ARCHITECT_DESIGN_REVIEW_AND_RISKS.md @docs/QA_AND_TEST_PLAN.md @docs/DOCUMENTATION_AGENT_ROLE.md @deployment/README.md @docs/GETTING_STARTED.md`
