# EvolveChat — Implementer Assignments (JPO → Implementer)

**Single place for:** task status table, execution order, copy-paste prompts for the Implementer, and JPO evaluation criteria. The **JPO** assigns batches and updates status; the **Implementer** works from this file and [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md).

**References:** [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md), [JPO_PROGRESS_EVALUATION.md](JPO_PROGRESS_EVALUATION.md), [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md), [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md). For **team context**, share [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) with JPO and Implementer. For **prioritising and assigning tests**, use [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) together with BACKLOG_DEMO_2_WEEKS and this file. For **status, estimates, scope, and blockers**, use [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md): it is the **single report** (informe único). The **Documentation Agent** maintains it and updates when: task status in this file §1 changes, there are new Implementer deliveries, or scope, estimates, or blockers change. **When assigning or evaluating a batch**, the JPO should use that report for the **current snapshot** and the **recommended next steps**.

---

## 1. Task status table

Status: ☐ Not started | 🔄 In progress | ✅ Done.  
Last table sync: **2026-04-24** (Implementer: code + UT evidence in repo; **JPO/QA** to confirm **IT7** stack run and mark final sign-off). Historical: **LE2.3** ✅ (2026-02-07); **IT1.1–IT1.3** ✅; **DX.1–DX.3** ✅. **JPO updates this table** after each batch or session.

**Next gate (assigned by JPO):** Close **TCI.10** (contract/docs alignment + FR-1..FR-4 sign-off packet), run **`deployment/tests/it7_twin_v2.py`** with full stack for **IT7.1–IT7.11** evidence, execute **T7R** checklist ([T7R_PRODUCTIZATION_GATES.md](T7R_PRODUCTIZATION_GATES.md)). Core implementation **TCI.1–TCI.9** is delivered in codebase (see Twin table evidence). Optional LoRA track remains JPO-gated after Twin sign-off.

**Architect — Twin IA (2026-04-24):** Reward scoring decisions and Implementer priorities (consent, ingest, procedural quality before reward polish) are in **[ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §8**. Backlog alignment: `BACKLOG.md` Epic 7, `BACKLOG_DEMO_2_WEEKS.md` §3.11 (TCI.7 row), `API_CONTRACTS.md` / `MEMORY_MODEL.md` (versioning rule).

### Week 1

| ID    | Module        | Description (summary)                    | Status   |
|-------|---------------|------------------------------------------|----------|
| F1.1  | frontend      | Chat UI, POST /chat, display response     | ✅ Done  |
| F1.2  | frontend      | session_id in state, send with every POST | ✅ Done  |
| G1.1  | api-gateway   | POST /chat → Orchestrator                 | ✅ Done  |
| G1.2  | api-gateway   | POST /feedback                            | ✅ Done  |
| G1.3  | api-gateway   | GET /health                               | ✅ Done  |
| O1.1  | orchestrator  | POST /chat, call LLM, return response     | ✅ Done  |
| O1.2  | orchestrator  | Memory: get last N turns, append turn     | ✅ Done  |
| L1.1  | llm-runtime   | Inference (Ollama/proxy), MODEL/BASE_URL  | ✅ Done  |
| M1.1  | memory-engine | Episodic: get_last_turns, append_turn     | ✅ Done  |
| M1.2  | memory-engine | Identity table (PostgreSQL), get_identity | ✅ Done (2026-02-06) |
| M1.3  | memory-engine | Persist feedback (session, message, +/-)  | ✅ Done  |
| D1.1  | deployment    | Dockerfiles (frontend, gateway, orch, mem, llm) | ✅ Done (5 images) |
| D1.2  | deployment    | docker-compose: DBs + app services        | ✅ Done (2026-02-06) |
| IT1.1 | [INT]         | E2E chat (Frontend → Gateway → Orch → LLM) | ✅ Done (2026-02-07; QA run) |
| IT1.2 | [INT]         | Memory in chat (2 turns, context + stored) | ✅ Done (2026-02-07; QA run) |
| IT1.3 | [INT]         | Health (Gateway, Orchestrator)            | ✅ Done (2026-02-07; QA run) |

*IT1.1–IT1.3:* **Test code** in `deployment/tests/it1_chat_and_health.py`. **QA run (2026-02-07):** All 9 tests passed (IT1.1–IT1.3, IT2.1–IT2.4) in 5.72 s (Ollama warm). **JPO marked IT1.1–IT1.3 ✅ Done** in §1 per QA report. See [RUN_TESTS_FOR_QA.md](RUN_TESTS_FOR_QA.md) §4.

### Week 2

| ID    | Module        | Description (summary)                    | Status   |
|-------|---------------|------------------------------------------|----------|
| F2.1  | frontend      | 👍/👎 per message, POST /feedback         | ✅ Done  |
| F2.2  | frontend      | Admin: history, stats, errors list        | ✅ Done (2026-02-06) |
| F2.3  | frontend      | LoRA version + rollback UI               | ☐ Not started |
| G2.1  | api-gateway   | GET /memory/history                      | ✅ Done  |
| G2.2  | api-gateway   | GET /admin/stats                         | ✅ Done  |
| G2.3  | api-gateway   | GET /admin/errors (negative feedback)    | ✅ Done (2026-02-06; memory-engine + api-gateway) |
| O2.1  | orchestrator  | Load identity, inject in system prompt   | ✅ Done |
| O2.2  | orchestrator  | Values in prompt; optional post-filter   | ✅ Done |
| O2.3  | orchestrator  | Load prompt-tuning rules, append to prompt | ✅ Done (2026-02-06; Implementer report) |
| O2.4  | orchestrator  | Functional emotions (state in prompt)   | ✅ Done (2026-02-06; JPO evaluation) |
| L2.1  | llm-runtime   | LoRA adapter load/list/rollback          | ☐ Not started |
| M2.1  | memory-engine | Vector store (Qdrant/FAISS), optional    | ☐ Not started |
| LE2.1 | learning-engine | Training example from 👎 (input, wrong, desired) | ✅ Done (2026-02-06; UT in tests/test_training_api.py) |
| LE2.2 | learning-engine | Store prompt rules; expose to Orchestrator | ✅ Done (2026-02-06) |
| LE2.3 | learning-engine | LoRA training script (optional)          | ✅ Done (2026-02-07; JPO eval) |
| D2.1  | deployment    | CI pipeline (build + test per module)    | ✅ Done (2026-02-06; .github/workflows/build-and-test.yml) |
| D2.2  | deployment    | Compose completo, demo en un comando     | ✅ Done (2026-02-07; JPO eval) |
| IT2.1 | [INT]         | Feedback E2E (persist + retrievable)     | ✅ Done (2026-02-06; JPO eval) |
| IT2.2 | [INT]         | Prompt tuning (rule in next prompt)     | ✅ Done (2026-02-06; JPO eval) |
| IT2.3 | [INT]         | Admin (history, stats, errors)           | ✅ Done (2026-02-06; JPO eval) |
| IT2.4 | [INT]         | Stack completo (docker-compose up)       | ✅ Done (2026-02-06; JPO eval) |
| LM3.1 | deployment/scripts | HW profiling script (Windows PowerShell): `deployment/scripts/Profile-TwinHostHardware.ps1` | ✅ Done |
| LM3.2 | llm-runtime/docs | Local model matrix `<10B`: `llm-runtime/docs/MODEL_MATRIX_LOCAL_UNDER_10B.md` | ✅ Done |
| LM3.3 | deployment/docs | Ollama benchmark + decision gate: `deployment/docs/OLLAMA_BENCHMARK_GATE.md` | ✅ Done |

### Twin IA Core (execution-ready backlog §3.11)

| ID | Module owner(s) | Deadline | Status | Evidence (UT/IT + notes + risks) |
|----|------------------|----------|--------|-----------------------------------|
| TCI.1 | personal-agent + api-gateway | 2026-05-02 | ✅ Done (pending QA IT7) | Gateway `TwinController` strip; VS Code extension compat; **IT7.7** in `deployment/tests/it7_twin_v2.py` |
| TCI.3 | api-gateway + orchestrator | 2026-05-02 | ✅ Done (pending QA IT7) | Deterministic `status_code` branches; **IT7.1–IT7.3**, **IT7.8** |
| TCI.4 | memory-engine | 2026-05-02 | ✅ Done (pending QA IT7) | `client_event_id` + idempotency; **IT7.4** |
| TCI.2 | personal-agent + memory-engine | 2026-05-09 | ✅ Done | `TwinStore` allowlist + `_SECRET_PATTERNS`; **UT7.1** `memory-engine/tests/test_twin_core.py` |
| TCI.5 | memory-engine + orchestrator | 2026-05-09 | ✅ Done (pending QA IT7) | Deterministic procedural aggregate; **UT7.3**, **IT7.9** |
| TCI.6 | orchestrator | 2026-05-09 | ✅ Done (pending QA IT7) | Injection + fallback; **IT7.5**, **IT7.6**, **IT7.11** |
| TCI.8 | frontend | 2026-05-16 | ✅ Done | `mapTwinIngestStatusToUiState`; **UT7.4** `frontend/src/AdminDashboardTwin.test.tsx` |
| TCI.9 | frontend + api-gateway | 2026-05-16 | ✅ Done (pending QA IT7) | Admin capture toggle + copy; **IT7.8** / **IT7.10** smokes |
| TCI.7 | learning-engine + memory-engine | 2026-05-23 | ✅ Done | `twin_reward_v1` + `reward_formula_id` in `TwinStore`; cohort helpers `learning-engine/training/twin_work_events.py` + tests; **UT7.2** |
| TCI.10 | docs + JPO + QA | 2026-05-23 | 🔄 In progress | Contracts/docs updated for Twin wave; **JPO** final FR packet + QA **§13** evidence still required |

**Release gates per batch:** contract -> functional -> QA -> ethics/copy -> demo.
**Out-of-scope rejection rule:** reject AGI-style expansion, unrestricted telemetry, and ungated continuous fine-tuning for this 2-month cycle.

*Demo value (BACKLOG §1.2, §3.8):* **DX.1** ✅ Done. **DX.2** ✅ Done (2026-02-07). **DX.3** ✅ Done (2026-02-07; JPO eval — error memory: learning-engine store + GET /learning/errors; gateway GET /v1/admin/learning-errors; admin "Error memory" section).

---

## 2. Execution order

Same as [BACKLOG_DEMO_2_WEEKS.md §5](BACKLOG_DEMO_2_WEEKS.md). Implement in this order to respect dependencies.

- **Week 1 parallel batch:**  
  F1.1, F1.2 | G1.1, G1.2, G1.3 | O1.1 | L1.1 | M1.1, M1.2, M1.3 | D1.1  
- **Then:** O1.2 (after M1.1), D1.2 (after D1.1).  
- **Then:** IT1.1, IT1.2, IT1.3 (when stack is runnable).

- **Week 2 parallel batch:**  
  F2.1, F2.2, F2.3 | G2.1, G2.2, G2.3 | O2.1, O2.2, O2.3, O2.4 | LE2.1, LE2.2, LE2.3 | M2.1 | L2.1 | D2.1, D2.2  
- **Dependencies:** O2.1 after M1.2; O2.3 after LE2.2; L2.1 after LE2.3 (if doing LoRA).  
- **Then:** IT2.1, IT2.2, IT2.3, IT2.4.

**Suggested next batches (from JPO):**  
Week-1/2 demo batches ✅. **Current gate:** **TCI.10** + **IT7** stack evidence + **T7R** (see §1 Twin table and [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) §1.1). LoRA track after JPO Twin sign-off.

### JPO decisions (2025-02-06, reply to Implementer report)

| Topic | Decision |
|-------|----------|
| **Order** | Confirmed: 1 → 2 → 3 → 4 → 5. Implement **D1.2 first**, then M1.2, then O2.1, etc. |
| **D1.2 — Ollama/LLM** | Include **llm-runtime as a service** in docker-compose (build from ../llm-runtime). llm-runtime proxies to Ollama. **Ollama on host:** set `OLLAMA_BASE_URL=http://host.docker.internal:11434` (Windows/Mac) or host network as needed so the llm-runtime container can reach Ollama. Document in README/GETTING_STARTED: "Run Ollama on host (e.g. `ollama serve` and pull model) before or in parallel; then `docker-compose up --build`." One command = full stack except Ollama. |
| **M1.2 — Identity storage** | **PostgreSQL** for the identity table (as in BACKLOG_DEMO_2_WEEKS). Use the existing Postgres service in Compose; schema: name, mission, tone, personality_traits, evolution_version; one initial row for EvolveChat. |

**Assigned batch (this cycle):** **TCI.10** (doc/contract final pass + any gap Doc/JPO finds) + **residual fixes** from IT7 QA run. **TCI.1–TCI.9** ✅ in codebase (2026-04-24).

**JPO evaluation DX.1 Option C (historical):** ✅ Complete. Twin wave: see Twin table above; JPO signs off after QA IT7 + T7R packet.

**JPO → Implementer (assign DX.1 Option C — permanent inline feedback):**

> Implementer, asigno el siguiente batch.
>
> **Siguiente batch asignado: DX.1 Option C** (feedback permanente e inline por mensaje).
>
> **Objetivo:** Sustituir el toast de 5 s del acknowledgment por un **bloque permanente junto a cada respuesta** del asistente, de modo que el estado de feedback sea **siempre visible** por mensaje: 👍 (positivo) / ninguno / 👎 (negativo; en el futuro + motivo opcional cuando exista el campo).
>
> **Requisitos (ARQ y JPO):**
> 1. **Compacto:** Una línea o icono + texto corto por mensaje (ej. “Feedback: 👎 — I will learn from this” o icono + tooltip). No un párrafo largo para no saturar en conversaciones largas.
> 2. **Accesibilidad:** Mantener o añadir atributos de accesibilidad en el bloque inline (p. ej. `role="status"`, `aria-live` donde corresponda) para que lectores de pantalla y teclado reciban la misma información.
>
> **Alcance:** Solo frontend. Cambios en `Chat.tsx` (y estilos si aplica): eliminar o no depender del setTimeout(5000) para el ack; mostrar el estado de feedback (y el texto de acknowledgment cuando sea 👎/👍) **inline con cada mensaje** del asistente, no como toast global. La API (POST /feedback) no cambia.
>
> **Referencias:** [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) §5.1, §5.2 (decisión Option C); [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) §8 (rationale ARQ). DoD: mismo criterio que DX.1 (mostrar acknowledgment tras 👎) pero de forma persistente e inline; UT que sigan pasando o se adapten al nuevo comportamiento.
>
> Al terminar, reporta; no inicies otro batch hasta que asigne. Prompt copy-paste en §3.

**JPO evaluation LE2.3 (2026-02-07) — LoRA paused for demo testing:**

> LE2.3 delivery accepted. Script, docs, and tests (13 passed) meet DoD. **LE2.3 marked ✅ Done in §1.**
>
> **Decision:** **LoRA integration (L2.1, F2.3, M2.1) is on hold.** Priority is to test the demo thoroughly (identity, values, prompt tuning, feedback, evolution panel) before introducing adapter load/rollback in llm-runtime and UI. The current demo uses only prompt tuning and base model; no adapter is loaded. When the demo is validated, JPO will assign L2.1 → F2.3 → M2.1 in that order. **Implementer:** Do not start L2.1, F2.3, or M2.1 until JPO assigns. **Current assigned batch:** DX.1 Option C (above).

**Implementer report (2026-02-06 — DX.1):** **DX.1** implemented per DEMO_FLOW_VALUE.md §2.1 step 3 and BACKLOG §1.2. After negative feedback (👎), the UI shows the acknowledgment: "Thanks. I've registered that my answer was improvable. I will learn from this." (positive: "Thanks for your feedback."). Implemented in frontend: `Chat.tsx` (state `feedbackAck`, set after successful `postFeedback`, cleared after 5s); `Chat.css` (`.chat-feedback-ack`); `api.ts` exports `FEEDBACK_ACK`; `api.test.ts` adds UT that assertion text matches design. **DX.1 ✅ Done.** Next in batch: DX.2 (evolution panel), then DX.3 (optional). Not starting DX.2 or DX.3 until JPO assigns.

**Implementer report (latest — DX.1 critical review):** "Reporte al JPO: DX.1 está implementado según DEMO_FLOW_VALUE.md y BACKLOG §1.2 y §3.8. Acknowledgment tras 👎 en UI, con UT. Documentación de estado y siguientes pasos alineada en IMPLEMENTER_ASSIGNMENTS §1 y §2, TEAM_TASKS_CURRENT, PROJECT_STATUS_REPORT y PROJECT_STATUS_SUMMARY. Listo para evaluación DoD y, si procede, asignación de DX.2."

**JPO evaluation DX.1:** Accepted against DoD §4 (acceptance criteria DEMO_FLOW_VALUE §2.1 step 3; UT in frontend; docs aligned). **DX.1 remains ✅ Done in §1.** **Next assigned: DX.2** (evolution panel in admin). See JPO message "assign DX.2 after DX.1 Done" in §2 above.

**Critical review DX.1 (per JPO — Implementer):** Rechecked against DEMO_FLOW_VALUE §2.1 step 3 and ARCHITECT_INDICACIONES_IMPLEMENTER §6. **Verified:** (1) Text matches design exactly. (2) Ack shown only after POST /feedback succeeds (in try block). (3) Placement: between messages and input; visible; `role="status"` and `aria-live="polite"`. (4) **Fix applied:** Previously, if the user sent feedback twice within 5s, the first setTimeout could clear the second ack. Now using a ref to clear the previous timeout when a new ack is set, so the latest ack stays for 5s. (5) UT in api.test.ts asserts FEEDBACK_ACK.negative/positive. DX.1 remains top priority; no further change until JPO evaluation.

**Implementer report (2026-02-07 — LE2.1 + D2.1):** LE2.1 Done (UT added, acceptance criteria covered). D2.1 Done (pipeline in .github/workflows/build-and-test.yml; on each push/PR: build and tests for frontend, api-gateway, orchestrator, memory-engine, learning-engine). Next batch pending JPO assignment; no DX started without explicit assignment.

**JPO evaluation LE2.1 and D2.1 (7 Feb 2026):** Implementer report accepted. **LE2.1:** Training example from 👎 (input, wrong, desired) in learning-engine; UT in test_training_api.py; acceptance criteria met. **D2.1:** CI pipeline in .github/workflows/build-and-test.yml; build + test per module on push/PR. **LE2.1 and D2.1 remain ✅ Done in §1.** Next batch **DX.1–DX.3** assigned below.

**JPO evaluation IT2.1–IT2.4 (6 Feb 2026):** Implementer delivered integration tests in `deployment/tests/it2_feedback_prompt_admin_stack.py` (IT2.1 feedback E2E, IT2.2 prompt tuning, IT2.3 admin history/stats/errors, IT2.4 full stack smoke). Conftest provides gateway/chat/feedback/admin/learning URLs. Acceptance from BACKLOG_DEMO_2_WEEKS §4.1 met; DoD §4 (IT implemented). **IT2.1–IT2.4 marked ✅ Done in §1.** Run with stack recommended for verification (same as IT1.x).

**Implementer report (2026-02-06, per JPO message):** IT2.1–IT2.4 not blocked on IT1.x. Test code confirmed in `deployment/tests/it2_feedback_prompt_admin_stack.py`; IT2.3 admin stats assertion updated to accept gateway camelCase (`totalConversations`, etc.). RUN_TESTS_FOR_QA updated with explicit **IT2.x** subsection: `pytest it2_feedback_prompt_admin_stack.py -v` in deployment/tests/ (with stack up). **QA / quien tenga stack:** run `docker-compose up` in deployment/, then `pytest it1_chat_and_health.py -v` in deployment/tests/ and report pass/fail; if pass, JPO marks IT1.1–IT1.3 Done in §1. Same for IT2.x when verifying: `pytest it2_feedback_prompt_admin_stack.py -v`.

**Implementer report (2026-02-06, siguiente tarea pendiente):** **LE2.1** — UT added in `learning-engine/tests/test_training_api.py` (POST/GET training-examples, GET learning/errors); LE2.1 marked ✅ Done. **D2.1** — GitHub Actions workflow added: `.github/workflows/build-and-test.yml` (frontend, api-gateway, orchestrator, memory-engine, learning-engine build + test on push/PR); `deployment/CI-CD.md` updated; D2.1 marked ✅ Done.

**Report to JPO and QA (Implementer):**

- **Para el JPO:** IT2.1–IT2.4 están cubiertos por código de tests y documentación. El estado en IMPLEMENTER_ASSIGNMENTS §1 (✅ Done) se mantiene. No se ha esperado a IT1.x; la verificación de IT1.x es independiente.
- **Para QA / quien tenga stack:**
  1. Ejecutar `docker-compose up` en `deployment/`.
  2. En `deployment/tests/`: `pytest it1_chat_and_health.py -v`
  3. Reportar pass/fail.
  4. Si IT1.x pasan, el JPO marcará IT1.1–IT1.3 Done en §1.
  5. Opcional: `pytest it2_feedback_prompt_admin_stack.py -v` para verificar IT2.1–IT2.4 con el mismo stack.
- Las mismas instrucciones están en IMPLEMENTER_ASSIGNMENTS.md §2 (este reporte) y en RUN_TESTS_FOR_QA.md §3 (report to JPO/QA).

**JPO decisions (ARQ message to JPO):**
- **Learning path for demo:** Either assign **LE2.1** (automatic rule from 👎) or document **manual rules** as demo path and ensure rules are added (e.g. POST /rules or script) before presenting. **Decision:** Assign **LE2.1** first so demo can show automatic rule from negative feedback; then DX.1–DX.2 with data.
- **Run IT1.1–IT1.3:** Assigned to QA / whoever has stack: run with stack up; if pass → JPO marks Done in §1; if fail → assign fixes before new features. See [RUN_TESTS_FOR_QA.md](RUN_TESTS_FOR_QA.md).
- **After O2.4 / IT2.x:** IT2.1–IT2.4 ✅ Done. Next: **LE2.1** (then DX.1–DX.2). When assigning **DX.2**, ensure there is data to show (rules from LE2.1 or manual); otherwise the evolution panel is empty.

**JPO evaluation O2.4 (6 Feb 2026):** O2.4 accepted. DoD §4 met: acceptance criteria (emotional state in prompt, style modulation), UT in test_identity_and_values_prompt.py, orchestrator-only change, no new API. ARCHITECTURE §4.3 and ARCHITECT_TO_JPO_MESSAGE already updated by Architect. **O2.4 marked ✅ Done in §1.**

**JPO → Implementer (6 Feb 2026):**

> Implementer, coordinación resuelta.
>
> Tu tarea del README en deployment/tests/ está dada por hecha.
>
> La priorización y la asignación del siguiente batch están en docs/TEAM_TASKS_CURRENT.md §2.4; tu estado y la regla de coordinación en §2.1.
>
> **Siguiente batch asignado: O2.4** (emociones funcionales en el orchestrator).
>
> Detalle y prompt listo en docs/IMPLEMENTER_ASSIGNMENTS.md §3 (O2.4).
>
> Cuando lo termines, reporta y no empieces el siguiente batch (LE2.1, IT2.x, etc.) hasta la próxima asignación.
>
> Si prefieres que el siguiente sea IT2.1–IT2.4 o LE2.1, dilo y te lo asigno en el mismo formato.

**JPO → Implementer (6 Feb 2026 — next batch after O2.4):**

> O2.4 está evaluado y marcado ✅ Done en §1.
>
> **Siguiente batch asignado: IT2.1–IT2.4** (tests de integración Semana 2): IT2.1 feedback E2E (persist + recuperable), IT2.2 prompt tuning (regla en siguiente prompt), IT2.3 admin (historial, stats, errores), IT2.4 stack completo (docker-compose up). Implementar en deployment/tests/ (pytest o equivalente), alineado con BACKLOG_DEMO_2_WEEKS §4.1 y QA_AND_TEST_PLAN. Al terminar, reporta; no empieces LE2.1 ni DX.1–DX.3 hasta que asigne.

**JPO → Implementer (update — demo value, DX.1–DX.3):**

> Implementer, el ARQ ha añadido tareas de valor de demo (learning from error). Cuando te asigne el siguiente batch después de IT2.x, puede ser LE2.1 o **DX.1–DX.3**. No empieces **DX.1–DX.3** hasta que yo te los asigne.
>
> Cuando te asigne el siguiente batch, puede ser IT2.x, LE2.1 o **DX.1–DX.3**. Para DX.1–DX.3: diseño en docs/DEMO_FLOW_VALUE.md; tareas en docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md §6 y BACKLOG_DEMO_2_WEEKS §1.2 y §3.8. Orden: **DX.1** (acknowledgment tras 👎) → **DX.2** (panel evolución en admin) → **DX.3** (opcional: memoria de error en learning-engine).
>
> Detalle completo: docs/JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md (sección "To Implementer").

**JPO → Implementer (6 Feb 2026 — after IT2.1–IT2.4 evaluation):**

> Implementer, IT2.1–IT2.4 evaluados contra DoD §4: **aceptado**. Tests en deployment/tests/it2_feedback_prompt_admin_stack.py; marcados ✅ Done en §1.
>
> **Siguiente batch asignado: LE2.1** (training example from 👎: input, wrong, desired). Según indicación del ARQ, el learning path del demo será LE2.1 (regla automática desde 👎) para que luego DX.2 tenga datos que mostrar en el panel de evolución. Al terminar LE2.1, reporta; no empieces DX.1–DX.3 hasta que asigne. Si prefieres otro orden, dilo.
>
> Recordatorio: cuando asigne DX.2, debe haber reglas (de LE2.1 o manuales) para que el panel no quede vacío.

**JPO → Implementer (7 Feb 2026 — after LE2.1 + D2.1 report):**

> Implementer, LE2.1 y D2.1 evaluados: **aceptados**. Marcados ✅ Done en §1.
>
> **Siguiente batch asignado: DX.1–DX.3** (valor de demo: learning from error). Orden: **DX.1** (acknowledgment tras 👎) → **DX.2** (panel evolución en admin) → **DX.3** (opcional: memoria de error en learning-engine). Empieza por **DX.1**.
>
> Diseño: docs/DEMO_FLOW_VALUE.md. Tareas: docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md §6, BACKLOG_DEMO_2_WEEKS §1.2 y §3.8. Para DX.2 asegura que haya datos (reglas de LE2.1 o manuales) para que el panel de evolución no quede vacío. Al terminar cada tarea (o el batch), reporta; no inicies otro batch hasta que asigne.

**JPO → Implementer (7 Feb 2026 — assign DX.2 after DX.1 Done):**

> Implementer, DX.1 evaluado: **aceptado**. Marcado ✅ Done en §1.
>
> **Siguiente tarea asignada: DX.2** (panel evolución en admin). En la zona admin, además de historial, stats y lista de errores, mostrar “Evolución” o “Aprendizaje aplicado”: reglas añadidas desde feedback y/o resumen (errores con corrección aplicada). Requiere que learning-engine o gateway expongan reglas recientes o resumen; si no hay datos aún, asegura que haya reglas (de LE2.1 o manuales) para que el panel no quede vacío.
>
> Diseño: docs/DEMO_FLOW_VALUE.md. Tareas: BACKLOG_DEMO_2_WEEKS §1.2 y §3.8 (DX.2). Al terminar, reporta; no inicies DX.3 hasta que asigne.

**Implementer report (to JPO — DX.2):**

> Estado en código: DX.2 está ya implementado en el repo: api-gateway expone GET /v1/admin/evolution y GET /v1/admin/learning-errors (LearningEngineClient); en el frontend, AdminDashboard tiene la sección "Evolution / Learning applied" que usa fetchEvolution y fetchLearningErrors, muestra rules count, lista de reglas y opcionalmente la lista de learning errors.

**JPO evaluation DX.2 (2026-02-07):** Implementer report and code verified. **Acceptance criteria (BACKLOG_DEMO_2_WEEKS §3.8):** Panel admin "Evolución" o "Aprendizaje aplicado" listing rules added from feedback and/or summary (errors with correction applied); gateway/learning-engine exposes recent rules or metadata. **Verified:** api-gateway AdminController exposes GET /v1/admin/evolution and GET /v1/admin/learning-errors; frontend AdminDashboard has section "Evolution / Learning applied" (aria-label), fetchEvolution/fetchLearningErrors, rules count, rules list, learning errors list, empty states. DoD §4 met (acceptance criteria, API in gateway; UT per backlog optional for demo). **DX.2 marked ✅ Done in §1.** Next in batch: DX.3 (optional); JPO will assign when needed.

**Implementer report (to JPO — status / next batch):**

> Estado de tareas asignadas: Hecho: LE2.1, D2.1, DX.1, DX.2 están ✅ Done. Siguiente en el batch: DX.3 (opcional: memoria de error en learning-engine), pero en los docs figura como "cuando JPO asigne" / "when JPO assigns". No hay un mensaje explícito del tipo "Siguiente batch asignado: DX.3" en §1 o §2. Conclusión: No hay ninguna tarea nueva asignada explícitamente ahora mismo. No inicio DX.3 (ni D2.2 ni otro batch) hasta que el JPO indique en IMPLEMENTER_ASSIGNMENTS o por mensaje algo como: "Siguiente batch: DX.3" (o el batch que corresponda). Si quieres que empiece ya con algo, asigna en ese formato el batch (p. ej. DX.3 o D2.2) y lo tomo como asignación y empiezo.

**JPO → Implementer (7 Feb 2026 — assign next batch):**

> Implementer, mensaje recibido. Tienes razón: no había un "Siguiente batch asignado" explícito tras DX.2.
>
> **Siguiente batch asignado: D2.2** (Compose completo, demo en un comando). BACKLOG_DEMO_2_WEEKS §3.7: Compose completo para demo con todos los servicios; documentar un comando para ejecutar la demo. A partir de D1.2, incluir los servicios necesarios y dejar documentado en deployment/ (y opcionalmente GETTING_STARTED) cómo levantar la demo con un comando (p. ej. `docker-compose up --build` y requisito de Ollama en host). Al terminar, reporta; no inicies otro batch hasta que asigne. DX.3 queda opcional; si más adelante quieres DX.3 o otro batch, lo asigno en el mismo formato.

**Implementer report (D2.2):** D2.2 delivered per BACKLOG_DEMO_2_WEEKS §3.7 (US6.3). Compose was already complete from D1.2 (all services present). **Changes:** (1) **deployment/README.md** — added "Demo in one command (D2.2)" section at top (prerequisite: Ollama on host; command: `cd deployment && docker-compose up --build`); updated Structure; aligned One-command run with D2.2. (2) **deployment/INSTRUCTIONS.md** — added "Demo in one command (D2.2)" bullet. (3) **deployment/docker-compose.yml** — header D1.2/D2.2. (4) **docs/GETTING_STARTED.md** — §5 title "… (one command) — D2.2". Deployment-only. **D2.2 report complete.** Not starting another batch until JPO assigns.

**JPO evaluation D2.2 (2026-02-07):** Implementer report and docs verified. **Acceptance criteria (BACKLOG_DEMO_2_WEEKS §3.7):** "Compose completo para demo: todos los servicios; documentar un comando para ejecutar demo" → **Demo funcional en un comando.** **Verified:** D1.2 already had all services (mongodb, postgres, memory-engine, learning-engine, llm-runtime, orchestrator, api-gateway, frontend); D2.2 added clear documentation: deployment/README.md "Demo in one command (D2.2)" at top (prereq Ollama + `cd deployment && docker-compose up --build`), INSTRUCTIONS.md, docker-compose.yml header, GETTING_STARTED.md §5 title. DoD §4 met (acceptance criteria; no new API; docs updated). **D2.2 marked ✅ Done in §1.**

**JPO → Implementer (7 Feb 2026 — after D2.2 evaluation):**

> Implementer, D2.2 evaluado: **aceptado**. Marcado ✅ Done en §1. La documentación del comando único y el prerequisito Ollama cumple el criterio de aceptación.
>
> **Siguiente batch:** **Ninguno asignado por ahora.** No empieces DX.3 ni otro batch hasta que indique en §2 o por mensaje algo como "Siguiente batch: DX.3" (o el que corresponda). Si en algún momento quiero que retomes trabajo, asignaré explícitamente en este formato. Mientras tanto, quedas en espera de asignación.

**JPO → Implementer (7 Feb 2026 — assign DX.3):**

> Implementer, para que no quedes parado, asigno el siguiente batch de forma explícita.
>
> **Siguiente batch asignado: DX.3** (memoria del error en learning-engine; opcional para PMV). BACKLOG_DEMO_2_WEEKS §1.2 y §3.8: al procesar 👎, guardar firma del error (problem_signature, mistake, correction, learned) en learning-engine y exponer para admin (p. ej. GET /admin/errors o endpoint que incluya “corrección aprendida”). Criterio de aceptación: admin ve “error → corrección aprendida”. Diseño: docs/DEMO_FLOW_VALUE.md. Tareas: docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md §6, BACKLOG_DEMO_2_WEEKS §1.2 y §3.8. Cambios en learning-engine (y api-gateway/frontend si hace falta para que admin vea los datos). Al terminar, reporta; no inicies otro batch hasta que asigne. Prompt listo en §3.

**Implementer report (DX.3):** DX.3 delivered per BACKLOG_DEMO_2_WEEKS §1.2 and §3.8 (optional: error memory). **Already implemented:** (1) **learning-engine:** On POST /training-examples (orchestrator on 👎), store.add_error_memory(problem_signature, mistake, correction, learned); GET /learning/errors returns {"errors": [...]}. (2) **api-gateway:** GET /v1/admin/learning-errors proxies to learning-engine. (3) **frontend:** AdminDashboard shows "Error memory" in Evolution section (mistake → correction, learned). Acceptance "admin sees error → correction learned" met. **Changes this cycle:** learning-engine README endpoints table (POST /training-examples, GET /learning/errors, GET /evolution) and DX.3 note; API_CONTRACTS.md Learning Engine section updated. UT: test_get_learning_errors_returns_200_and_list. **DX.3 report complete.** Not starting another batch until JPO assigns.

**JPO evaluation DX.3 (2026-02-07):** Implementer report and delivery verified. **Acceptance criteria (BACKLOG_DEMO_2_WEEKS §3.8):** "Al procesar 👎, guardar firma del error (problem_signature, mistake, correction, learned) y exponer para admin" → **Admin ve "error → corrección aprendida".** **Verified:** learning-engine stores error memory (store.add_error_memory), GET /learning/errors; api-gateway GET /v1/admin/learning-errors; frontend AdminDashboard "Error memory" (mistake → correction, learned badge). Docs updated (README, API_CONTRACTS). UT present (test_get_learning_errors_returns_200_and_list). DoD §4 met. **DX.3 marked ✅ Done in §1.** Batch DX.1–DX.3 completo. No new batch assigned; Implementer remains on hold until JPO assigns next.

**JPO → Implementer (7 Feb 2026 — after DX.3 evaluation):**

> Implementer, DX.3 evaluado: **aceptado**. La memoria del error (learning-engine + gateway + admin "Error memory") y la documentación cumplen el criterio de aceptación. **DX.3 marcado ✅ Done en §1** (evaluación en §2).
>
> **Siguiente batch:** **Ninguno asignado por ahora.** El batch de valor demo (DX.1–DX.3) está cerrado. No empieces otro batch hasta que indique en §2 o por mensaje. Si asigno algo más (p. ej. otra tarea del backlog), lo indicaré en el mismo formato.

**JPO → Implementer (7 Feb 2026 — assign optional batches by priority):**

> Implementer, asigno las tareas opcionales **por orden de prioridad**. Todas son opcionales para el PMV; el demo ya está listo sin ellas.
>
> **Orden de batches (prioridad 1 → 4):**
> 1. **LE2.3** — LoRA training script (learning-engine). Base del flujo LoRA; 8 GB GPU. BACKLOG_DEMO_2_WEEKS, learning-engine/INSTRUCTIONS.md, docs/LEARNING_AND_LORA.md.
> 2. **L2.1** — LoRA adapter load/list/rollback (llm-runtime). Depende de tener adapters (LE2.3 o manual). BACKLOG_DEMO_2_WEEKS, llm-runtime/INSTRUCTIONS.md.
> 3. **F2.3** — LoRA version + rollback UI (frontend). Usa API de L2.1. BACKLOG_DEMO_2_WEEKS, frontend/INSTRUCTIONS.md.
> 4. **M2.1** — Vector store Qdrant/FAISS (memory-engine). Independiente; RAG. BACKLOG_DEMO_2_WEEKS, memory-engine/INSTRUCTIONS.md, docs/MEMORY_MODEL.md.
>
> **Siguiente batch asignado: LE2.3.** Al terminar, reporta; no empieces L2.1 hasta que evalúe y asigne. Prompts en §3. Si prefieres otro orden (p. ej. M2.1 antes que LoRA), dilo.

**JPO evaluation IT1.1–IT1.3 (2026-02-07; QA report):** QA reported all 9 integration tests passed (IT1.1–IT1.3, IT2.1–IT2.4) in 5.72 s with stack up and Ollama warm. **IT1.1, IT1.2, IT1.3 marked ✅ Done in §1.** Integration test closure complete for Week 1 and Week 2 demo scope.

**Implementer report (LE2.3 — 7 Feb 2026):** **LE2.3** delivered per BACKLOG_DEMO_2_WEEKS and AGENT_TASKS US3.3. **Changes:** (1) **learning-engine/updater/lora_train.py** — LoRA training script: load frozen base model (transformers + PEFT), train on examples from `--examples` JSON or `--le-url` (GET /training-examples), save versioned adapter to `output_dir/adapters/<version>`. Supports `--dry-run` for validation without GPU. (2) **learning-engine/requirements-train.txt** — optional deps for training (torch, transformers, peft, accelerate, datasets). (3) **learning-engine/README.md** — section "LoRA training (LE2.3)" with GPU ~8 GB, install and run instructions. (4) **docs/LEARNING_AND_LORA.md** — LE2.3 subsection (script location, GPU, input/output). (5) **learning-engine/tests/test_lora_train.py** — UTs for load_examples_from_file, build_text_pairs, dry_run (no GPU). **Acceptance:** Trained and versioned adapter produced by script; doc GPU/env. **Tests:** `python -m pytest tests/ -v` in learning-engine: 13 passed (including 6 LE2.3 tests). Not starting L2.1 until JPO evaluates and assigns.

---

## 3. Copy-paste prompts for the Implementer

Use these to open a chat and assign tasks. **@ mention:** `PROJECT_INSTRUCTIONS.md`, `docs/BACKLOG_DEMO_2_WEEKS.md`, `docs/AGENT_TASKS.md`, `docs/ARCHITECTURE.md`, `docs/API_CONTRACTS.md`, and the **module** README + INSTRUCTIONS (and module-specific docs: MEMORY_MODEL, IDENTITY_VALUES_EMOTIONS, LEARNING_AND_LORA when relevant). See [AGENT_ROLES_AND_ONBOARDING.md §3.1](AGENT_ROLES_AND_ONBOARDING.md).

### Example: Implement M1.2 (identity table)

> You are implementing **M1.2** from BACKLOG_DEMO_2_WEEKS (identity table in memory-engine). Work as the Implementer: follow BACKLOG_DEMO_2_WEEKS and AGENT_TASKS, only change memory-engine. Add UT when required; update API_CONTRACTS and memory-engine README if you add or change APIs.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md @docs/MEMORY_MODEL.md @docs/IDENTITY_VALUES_EMOTIONS.md @memory-engine/README.md @memory-engine/INSTRUCTIONS.md

### Example: Implement D1.2 (docker-compose with app services)

> You are implementing **D1.2** from BACKLOG_DEMO_2_WEEKS (docker-compose with api-gateway, orchestrator, memory-engine, llm-runtime, frontend). Work as the Implementer: follow BACKLOG_DEMO_2_WEEKS and AGENT_TASKS, only change deployment. Use env.example for variables; ensure `docker-compose up --build` runs the full stack.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/GETTING_STARTED.md @deployment/README.md @deployment/INSTRUCTIONS.md

### Example: Implement D2.2 (Compose completo, demo en un comando) — current assignment

> You are the Implementer for EvolveChat. Implement **D2.2** from BACKLOG_DEMO_2_WEEKS: complete Compose for demo (all services); document one command to run the demo. Build on D1.2; include all required services; document in deployment/ (and optionally GETTING_STARTED) how to run the demo (e.g. `docker-compose up --build`; Ollama on host requirement). Work as the Implementer: only change deployment. Report back to JPO when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/GETTING_STARTED.md @deployment/README.md @deployment/INSTRUCTIONS.md

### Example: Implement O2.1 + O2.2 (identity + values in orchestrator)

> You are implementing **O2.1** and **O2.2** from BACKLOG_DEMO_2_WEEKS (load identity and inject in prompt; add fixed values from IDENTITY_VALUES_EMOTIONS). Work as the Implementer: follow BACKLOG_DEMO_2_WEEKS and AGENT_TASKS, only change orchestrator. Add UT; update API_CONTRACTS if needed.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md @docs/MEMORY_MODEL.md @docs/IDENTITY_VALUES_EMOTIONS.md @orchestrator/README.md @orchestrator/INSTRUCTIONS.md

### Example: Implement LE2.2 + O2.3 (prompt tuning)

> You are implementing **LE2.2** (store prompt rules, expose to Orchestrator) and **O2.3** (load rules and append to system prompt) from BACKLOG_DEMO_2_WEEKS. Work as the Implementer: change learning-engine and orchestrator only. Add UT/IT when required; update API_CONTRACTS if you add endpoints.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md @docs/LEARNING_AND_LORA.md @learning-engine/README.md @learning-engine/INSTRUCTIONS.md @orchestrator/README.md @orchestrator/INSTRUCTIONS.md

### Example: Implement G2.3 + F2.2 errors (admin error dashboard)

> You are implementing **G2.3** (GET /admin/errors) and **F2.2** (admin errors list in UI) from BACKLOG_DEMO_2_WEEKS. Work as the Implementer: change api-gateway and frontend only. Memory or learning-engine must expose negative feedback data; add UT/IT; update API_CONTRACTS.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md @api-gateway/README.md @api-gateway/INSTRUCTIONS.md @frontend/README.md @frontend/INSTRUCTIONS.md

### Example: Implement O2.4 (functional emotions)

> You are the Implementer for EvolveChat. Implement **O2.4** from BACKLOG_DEMO_2_WEEKS: functional emotions (e.g. confidence, doubt, curiosity) as state that modulates tone in the prompt. Change orchestrator only. Add UT; update README if needed. Report back to JPO when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/BRAIN_ARCHITECTURE_SCIENCE.md @orchestrator/README.md @orchestrator/INSTRUCTIONS.md

### Example: Implement IT2.1–IT2.4 (integration tests Week 2) — current assignment

> You are the Implementer for EvolveChat. Implement **IT2.1–IT2.4** from BACKLOG_DEMO_2_WEEKS: integration tests for feedback E2E (persist + retrievable), prompt tuning (rule in next prompt), admin (history, stats, errors), and full stack (docker-compose up). Add tests in deployment/tests/ (pytest), aligned with BACKLOG_DEMO_2_WEEKS §4.1 and QA_AND_TEST_PLAN. Use same pattern as it1_chat_and_health.py. Report back to JPO when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/QA_AND_TEST_PLAN.md @deployment/tests/README.md @deployment/tests/it1_chat_and_health.py

### Example: Implement LE2.1 (training example from 👎)

> You are the Implementer for EvolveChat. Implement **LE2.1** from BACKLOG_DEMO_2_WEEKS: from negative feedback (👎) + conversation, build a training example (input_context, wrong_output, desired_output or correction). Store it in learning-engine; use feedback data from memory-engine (M1.3). Work as the Implementer: change learning-engine (and optionally orchestrator if you need to trigger or pass feedback context). Add UT; update API_CONTRACTS/README if you add endpoints. Report back to JPO when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/API_CONTRACTS.md @docs/LEARNING_AND_LORA.md @learning-engine/README.md @learning-engine/INSTRUCTIONS.md

### Example: Implement LE2.3 (LoRA training script) — current assignment

> You are the Implementer for EvolveChat. Implement **LE2.3** from BACKLOG_DEMO_2_WEEKS (optional): LoRA training script — load frozen base model, train on examples (from LE2.1 or manual), save versioned adapter; minimal validation. Acceptance: trained and versioned adapter. Change learning-engine only. Document GPU/env requirements (e.g. 8 GB GPU per LEARNING_AND_LORA); add UT if feasible; update README/API_CONTRACTS if you add endpoints. Report back to JPO when done. Next in optional order: L2.1 (adapter load/rollback), then F2.3, M2.1. Do not start another batch until JPO assigns.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/AGENT_TASKS.md @docs/ARCHITECTURE.md @docs/LEARNING_AND_LORA.md @learning-engine/README.md @learning-engine/INSTRUCTIONS.md

### Example: Implement DX.1 (acknowledgment after 👎)

> You are the Implementer for EvolveChat. Implement **DX.1** from the demo value flow: when the user sends negative feedback (👎), the system must show an **acknowledgment** (e.g. "Thanks. I've registered that my answer was improvable. I will learn from this."). This can be: (a) a message returned from the feedback API and shown in the UI, or (b) a toast/UI message after 👎. Design: docs/DEMO_FLOW_VALUE.md §2.1 step 3. Tasks: docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md §6, BACKLOG_DEMO_2_WEEKS §1.2 and §3.8. Change frontend (and optionally api-gateway/orchestrator if the acknowledgment comes from the backend). Add UT if needed. Report back to JPO when done. Next in batch: DX.2 (evolution panel), then DX.3 (optional).  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/DEMO_FLOW_VALUE.md @docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md @docs/BACKLOG_DEMO_2_WEEKS.md @frontend/README.md @frontend/INSTRUCTIONS.md @docs/API_CONTRACTS.md

### Example: Implement DX.1 Option C (permanent inline feedback per message) — current assignment

> You are the Implementer for EvolveChat. **Assigned batch: DX.1 Option C.** Replace the 5 s toast acknowledgment with a **permanent inline block next to each assistant message**, so feedback state is always visible per message: 👍 / none / 👎 (and when implemented, + optional reason). **Requirements:** (1) **Compact:** one line or icon + short text per message (e.g. "Feedback: 👎 — I will learn from this"). (2) **Accessibility:** preserve or add attributes (e.g. `role="status"`, `aria-live`) on the inline block. **Scope:** frontend only — `Chat.tsx` (and styles); remove or stop relying on setTimeout(5000); show feedback state inline with each assistant message. No API changes. **Refs:** docs/DEMO_SCRIPT_MESSAGES.md §5.1, §5.2; docs/ARCHITECT_TO_JPO_MESSAGE.md §8. DoD: same as DX.1 (show acknowledgment after 👎) but persistent and per-message; UT pass or adapt. Report back to JPO when done; do not start another batch until assigned.  
> @PROJECT_INSTRUCTIONS.md @docs/DEMO_SCRIPT_MESSAGES.md @docs/ARCHITECT_TO_JPO_MESSAGE.md @docs/DEMO_FLOW_VALUE.md @frontend/README.md @frontend/INSTRUCTIONS.md @docs/API_CONTRACTS.md

### Example: Implement DX.2 (evolution panel in admin)

> You are the Implementer for EvolveChat. Implement **DX.2** from the demo value flow: in the admin area, add an **evolution** or **learning applied** panel that lists rules added from feedback and/or a summary (e.g. errors with correction applied). This may require the learning-engine or api-gateway to expose recent rules or metadata; if no endpoint exists, add one. Ensure there is data to show (rules from LE2.1 or manual entries) so the panel is not empty. Design: docs/DEMO_FLOW_VALUE.md. Tasks: BACKLOG_DEMO_2_WEEKS §1.2 and §3.8 (DX.2). Change frontend (admin) and api-gateway/learning-engine as needed. Add UT if required. Report back to JPO when done. Next in batch: DX.3 (optional).  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/DEMO_FLOW_VALUE.md @docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md @frontend/README.md @frontend/INSTRUCTIONS.md @docs/API_CONTRACTS.md @learning-engine/README.md

### Example: Implement DX.3 (memory of error in learning-engine) — current assignment

> You are the Implementer for EvolveChat. Implement **DX.3** from the demo value flow (optional): when processing negative feedback (👎), learning-engine must save an error signature (problem_signature, mistake, correction, learned) and expose it for admin (e.g. extend GET /admin/errors or add an endpoint that includes "correction learned"). Acceptance: admin sees "error → correction learned". Design: docs/DEMO_FLOW_VALUE.md. Tasks: BACKLOG_DEMO_2_WEEKS §1.2 and §3.8 (DX.3), ARCHITECT_INDICACIONES_IMPLEMENTER.md §6. Change learning-engine (and api-gateway/frontend if needed so admin can see the data). Add UT if required. Report back to JPO when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/DEMO_FLOW_VALUE.md @docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md @learning-engine/README.md @learning-engine/INSTRUCTIONS.md @docs/API_CONTRACTS.md

### Example: Implement DX.1–DX.3 (full demo value batch)

> You are the Implementer for EvolveChat. Implement **DX.1–DX.3** (demo value — learning from error): **DX.1** acknowledgment after 👎 (user sees "I will learn from this"); **DX.2** evolution panel in admin (errors, rules added, learning applied); **DX.3** (optional) memory of error in learning-engine. Order: DX.1 → DX.2 → DX.3. Design: docs/DEMO_FLOW_VALUE.md; tasks: docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md §6, BACKLOG_DEMO_2_WEEKS §1.2 and §3.8. For DX.2 ensure there is data to show (rules from LE2.1 or manual). Report back when done.  
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/DEMO_FLOW_VALUE.md @docs/ARCHITECT_INDICACIONES_IMPLEMENTER.md @frontend/README.md @frontend/INSTRUCTIONS.md @docs/API_CONTRACTS.md

### Example: Implement LM3.1–LM3.3 (current JPO assignment — Twin IA local model baseline)

> You are the Implementer for EvolveChat. Implement **LM3.1–LM3.3** from BACKLOG_DEMO_2_WEEKS §3.10.
>
> **LM3.1:** Add a PowerShell runbook/script to profile local hardware on Windows (CPU, RAM total/free, GPU, VRAM, `nvidia-smi`) and document usage in deployment/docs.
>
> **LM3.2:** Add a local model matrix for Twin IA with open models **<10B** (primary/secondary/fallback) for two scenarios: (A) RTX 4060 8GB VRAM, (B) machine with 64GB RAM.
>
> **LM3.3:** Add benchmark commands (Ollama) and a decision gate (quality/speed threshold) to choose the operational model for Twin IA. Include exact commands and acceptance criteria.
>
> Scope: docs + deployment scripts (+ llm-runtime docs if needed), no unrelated module changes. Report to JPO when done and do not start next batch until assigned.
>
> @PROJECT_INSTRUCTIONS.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/ARCHITECTURE.md @docs/LEARNING_AND_LORA.md @deployment/README.md @deployment/INSTRUCTIONS.md @llm-runtime/README.md

### Example: Implement T7V2.1–T7V2.4 (current JPO assignment — Twin IA UX/contract hardening)

> You are the Implementer for EvolveChat. Implement **T7V2.1–T7V2.4** from BACKLOG_DEMO_2_WEEKS §3.9 with strict scope from `FUNCIONAL_TWIN_IA_CORE.md`.
>
> **T7V2.1:** consent/onboarding copy for capture ON/OFF and operator control.
>
> **T7V2.2:** deterministic ingest acknowledgment taxonomy and stable response handling for `/v1/twin/events` (`accepted`, `ignored_capture_disabled`, `unauthorized`) with tests.
>
> **T7V2.3:** procedural hint message pack aligned with branding/ethics.
>
> **T7V2.4:** demo script messages for twin flow (save -> ingest -> procedural summary -> better answer).
>
> Scope: frontend + api-gateway + orchestrator + docs/contracts only as needed; no unrelated refactors. Report evidence mapped to FR-1..FR-4 and UT/IT.
>
> @PROJECT_INSTRUCTIONS.md @docs/FUNCIONAL_TWIN_IA_CORE.md @docs/BACKLOG_DEMO_2_WEEKS.md @docs/API_CONTRACTS.md @docs/ETHICS_AND_TRACEABILITY.md @docs/NAMING_AND_BRANDING.md @docs/DEMO_SCRIPT_MESSAGES.md

---

## 4. JPO evaluation of the Implementer

### 4.1 Definition of Done (per task)

A task is **Done** when:

- **Acceptance criteria** from BACKLOG_DEMO_2_WEEKS are met for that task.
- **UT** added when required (see BACKLOG_DEMO_2_WEEKS “UT” column).
- **IT / [INT]** run when applicable (e.g. after D1.2 for IT1.x; after O2.3 for IT2.2).
- **API_CONTRACTS** (and module README) updated if the task added or changed an API.
- **No regressions** on chat, feedback, or admin flows already working.

### 4.2 How to evaluate

1. **Run module tests:** `npm test` (frontend), `dotnet test` (api-gateway), `pytest` (orchestrator, memory-engine, learning-engine) in the changed module(s).
2. **Run relevant IT or [INT]:** e.g. `docker-compose up` then run IT1.1–IT1.3 or Postman/curl for E2E chat and health.
3. **Check acceptance:** Compare behaviour to BACKLOG_DEMO_2_WEEKS acceptance criteria for the task.
4. **Update status** in §1: set task to 🔄 In progress when assigned, ✅ Done when DoD is met (or ☐ if reverted).

The **JPO** (or human) updates the status table in §1 after each batch or session.

---

## 5. How to use in practice

| Step | Who        | Action |
|------|------------|--------|
| 1    | JPO / Human | Open this file; pick the next batch (e.g. M1.2, then D1.2, then O2.1). |
| 2    | Human      | Open a Cursor chat; set Implementer (prompt + @ from AGENT_ROLES_AND_ONBOARDING); paste an assignment prompt from §3. |
| 3    | Implementer | Implement; add UT/IT per backlog; update API_CONTRACTS if needed. |
| 4    | JPO        | Run tests and check acceptance (§4); update status in §1 (e.g. M1.2 → ✅). |
| 5    | Integration | When a flow is ready, run the corresponding IT (IT1.1–IT1.3 or IT2.1–IT2.4) or ask Documentation Agent to update tests/traceability. |

When **assigning** or **evaluating**, the JPO/human can @ mention: `docs/JPO_PROGRESS_EVALUATION.md`, `docs/IMPLEMENTER_ASSIGNMENTS.md`, and `docs/PROJECT_STATUS_REPORT.md` (status, estimates, scope, blockers — maintained by Documentation Agent) for context.
