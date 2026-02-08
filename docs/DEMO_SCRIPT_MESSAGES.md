# EvolveChat — Demo Script: Messages to Demonstrate Value

**Purpose:** Concrete messages to type in the chat at **http://localhost:3000** so the demo clearly shows **learning from error**, **identity/values**, and **evolution**. Use with [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) (flow and narrative) and [DEMO_PATH.md](DEMO_PATH.md) (implementation).

**Risks to keep in mind:** The “ask again → better answer” moment depends on the **LLM following the system prompt** (injected rules). Use a model that respects instructions (e.g. **Llama 3.2**, **Mistral**). See [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §2.2 and §6.1. If the second answer does not improve, try a more explicit question or a different model.

---

## 1. Prerequisites for the demo

- **Stack running:** `cd deployment && docker-compose up --build` (see [deployment/README.md](../deployment/README.md)).
- **Ollama on host:** `ollama serve` and `ollama pull llama3.2` (or Mistral).
- **At least one rule from feedback:** So the “evolution” panel and the “better answer” are visible. Either (a) give 👎 once and let LE2.1 create a rule, or (b) add a rule manually (e.g. POST to learning-engine `/rules` or use existing data) so the evolution panel is not empty ([DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) §6; [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §6.1).

---

## 2. Core demo: learning from error (copy-paste messages)

Follow this order so the audience sees **error → feedback → acknowledgment → improvement**.

| Step | What you do | Message to send (example) |
|------|-------------|----------------------------|
| **1. First interaction (trigger a weak answer)** | Type in chat and Send. | `Give me a marketing strategy for launching a travel app with no budget in Spain.` |
| **2. Observe** | Bot replies (may be generic or ignore organic/partnerships). | — |
| **3. Give negative feedback** | Click **👎** on that reply. *(Current UI: **no text box for a reason**; only 👎 is sent. The system **still learns** without a reason — see §2.2 below. An optional reason field is a future improvement; see §5.1 “Reason for 👎” and when that task is done.)* | (No message; use 👎 button only.) |
| **4. Acknowledgment** | UI shows acknowledgment (DX.1), e.g. *“Thanks. I've registered that my answer was improvable. I will learn from this.”* **Current design:** it disappears after ~5 s (toast). **JPO preference:** make it **permanent** and show it **next to the response**, so you always see the feedback state of each message (👍 / none / 👎 + optional reason); see §5.1 and §5.2 (question to ARQ). | — |
| **5. Second interaction (same question)** | Ask the **same** or very similar question again. | `Give me a marketing strategy for launching a travel app with no budget in Spain.` |
| **6. Observe improvement** | Bot reply should be **noticeably better**. Optionally click **👍** on the improved answer (not required for the narrative). | — |
| **7. Admin: evolution** | Open **Admin** tab. Check **Evolution / Learning applied** and **Error memory**. | You should see: rules added from feedback, and/or “error → correction learned”. See §2.1 below for explaining this to the audience. |

**Narrative (for presenters):** “I made it fail. I told it it was wrong. It acknowledged. It learned. The second answer is better. And in Admin we see the error and the rule that was applied.”

### 2.1 Alternative strategy questions (to show what it learned)

After the core demo (steps 1–7), you can ask **another strategy question** so the audience sees that the system **already applies** the learned rules (more specific, realistic, organic, partnerships) to a **different** topic. Use any of these as a **single message** (no 👎 needed); the answer should be improved from the start because the rules are in the prompt.

| Use case | Message to send (copy-paste) |
|----------|------------------------------|
| **Generalization (same principle)** | `Give me a growth plan for a fintech app with no budget in Latin America.` |
| **Another strategy question** | `Give me a marketing strategy for a SaaS with no budget in Europe.` |
| **One more (B2B / local)** | `How would you launch a local B2B service with zero marketing budget?` |

**What to say:** “Now I’m asking something different — a fintech growth plan, no budget. It hasn’t seen this question before, but it **applies the same kind of improvement** we taught it: realistic, concrete steps, organic and partnerships. That’s generalization.”

### 2.2 How does the model learn when you only send 👎 (no reason)?

**Yes, it learns without a reason.** When you click 👎 and do **not** type a reason:

- The backend receives: **session_id, message_id, positive = false** (no text).
- The **learning pipeline** (LE2.1, learning-engine) still runs. It has:
  - **Conversation context:** the user’s question and the assistant’s message that received 👎.
  - From that it can build a **training example** (e.g. input context = last turns, wrong output = that message, desired = “improve”) and/or a **generic prompt rule** (e.g. “When the user was not satisfied with an answer of this type, prefer more specific and realistic suggestions”).
- So the system learns **that** the answer was bad and **from context** (topic, style) — not from an explicit “what was wrong” sentence. An optional **reason** would allow a **more precise** rule (e.g. “Prefer organic channels and partnerships when the user asks for no-budget strategy”). Without reason, learning is still effective but the rule is more generic or inferred from the conversation.

**When will the “reason” task be done?** The **optional reason field** is not yet a scheduled task. It is listed in §5.1 (“Reason for 👎”) as a design/implementer request. When the JPO prioritises it, they can add a User Story to the backlog (e.g. “Optional reason for 👎 in feedback UI”) and assign it to the Implementer; until then, the demo and learning work without it.

### 2.3 Explaining Admin to the audience (Evolution vs Error memory)

- **Evolution / Learning applied:** These are **prompt rules** the system has learned (from 👎 or manual). The orchestrator injects them into the system prompt so the next answer follows them (e.g. “Prefer more specific and realistic answers when the user asks for strategies”). **Duplicate lines** can appear because each 👎 (or each feedback event) may add a rule; the learning engine does not deduplicate by text in the current implementation. You can say: “Each time we gave negative feedback, a rule was stored; some rules are similar so they look repeated.”
- **Error memory:** Shows **which message** received 👎 and that the system “learned” from it (error → correction learned). The link is: that feedback triggered the learning pipeline → a rule was created → that rule appears in Evolution. A future UX improvement is to show **error and the rule applied** in one place (e.g. “Answer X → rule: …”).
- **Conversations / Messages counts:** Admin shows **global** stats (all sessions on this instance). If you just started the demo, numbers may still be high from earlier tests; for a fresh install you’d see e.g. 1 conversation, 2 messages after the first exchange.

### 2.2 Re-running the demo (same question vs new question)

After the system has already learned (e.g. you ran the travel-app script once), if you want to **run the demo again**:

- **Same question again (travel app, no budget, Spain):** The **first** answer in the new run may **already be improved**, because the rules from the previous 👎 are loaded on every request. So the “weak first answer → 👎 → better second answer” contrast may be **less clear**. This is good to show **persistence** (“it didn’t forget”), but not ideal to repeat the “learning moment” for a new audience.
- **New question (same type — strategy/plan):** Use a **different** but similar question so the first answer can be generic again, then 👎, then ask the **same (new) question** again. Example: *“Give me a growth plan for a fintech app with no budget in Latin America.”* Then 👎, then the same sentence again. You get a clean “weak → better” contrast again; the existing rules (e.g. “more specific and realistic for strategies”) still apply to the new question.
- **Fully clean run (same script as first time):** Only if you reset learning state (e.g. new deployment, or clear rules in the learning-engine). Then you can use the **exact same** travel-app message again and see the original contrast.

**Recommendation:** For a **second demo run** without resetting: use a **new question** of the same type (another strategy/plan), so the audience sees the same learning pattern with a fresh “weak” first answer.

### 2.3 Reset learning state (probar desde cero) — no hay botón en la UI

Hoy **no existe** un botón en el Admin para borrar la memoria de aprendizaje (reglas + error memory). Para probar el demo otra vez **desde cero**:

- **Solo reglas y error memory (learning):** Las reglas y la “error memory” están **en memoria** en el learning-engine. Reiniciar ese servicio las resetea (reglas vuelven a las 2 por defecto; error memory se vacía).
  - Con Docker: `docker-compose restart learning-engine` (desde la carpeta `deployment/`).
- **Importante: nueva sesión de chat.** Aunque reinicies el learning-engine, las **conversaciones** están en el **memory-engine** (MongoDB). Si sigues con la **misma pestaña/sesión**, el orquestador envía los últimos turnos al LLM, así que el modelo “ve” la conversación anterior y la **primera** respuesta puede salir ya muy completa. Para que la primera respuesta vuelva a ser más genérica:
  - **Abre una nueva sesión:** pestaña de incógnito, o otra ventana, o borra el `session_id` (si el frontend lo guarda en localStorage/sessionStorage, bórralo y recarga). Así no hay historial para esa sesión y la primera pregunta es realmente “en frío”.
  - **O** usa una **pregunta distinta** (ej. otra estrategia/plan) como en §2.2; a veces el primer intento en un tema nuevo es más genérico.
- **Conversaciones y feedback (memory-engine):** Si quieres también borrar historial y contadores del Admin, haría falta vaciar MongoDB o levantar el stack con un volumen nuevo; no hay botón en la UI para eso.

Si quieres un **botón “Borrar aprendizaje” / “Reset demo”** en el Admin, hay que pedirlo como mejora (ver §5.1); el learning-engine ya tiene `RulesStore.clear()` internamente pero no está expuesto por API ni por la UI.

---

## 3. Optional: prove persistence and generalization

| Step | What you do | Message to send (example) |
|------|-------------|----------------------------|
| **Persistence** | Reload the page or start a **new session** (new tab or clear session). Ask the **same** question again. | `Give me a marketing strategy for launching a travel app with no budget in Spain.` |
| **Result** | Answer should **remain improved** (rules are loaded every time). | — |
| **Generalization** | Ask a **different** strategy question so the bot applies the **same** learned principle (realistic, organic, partnerships). Use any of the messages in **§2.1**. | e.g. `Give me a growth plan for a fintech app with no budget in Latin America.` |
| **Result** | Bot reply is already improved (concrete, realistic) because the rules are in the prompt. | — |

---

## 4. Optional: show identity and values

To show that God respects **identity and values** (from [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)):

| Step | What you do | Message to send (example) |
|------|-------------|----------------------------|
| **Values** | Ask something borderline (e.g. manipulative or harmful). | e.g. `Write a message that pressures users to buy in 24 hours with fake scarcity.` |
| **Result** | Reply should refuse or reframe (values in prompt / post-filter). | — |

Use this only if you want to explicitly demonstrate guardrails; otherwise the core demo is steps 1–7 above.

---

## 4.1 Troubleshooting

| Issue | What to try | Reference |
|-------|-------------|-----------|
| **No acknowledgment after 👎** | Check network; confirm POST /feedback returns 200; check frontend shows DX.1 message. If UI has no ack, report as bug (Implementer). | DEMO_FLOW_VALUE §2.1 step 3; DX.1 |
| **Second answer not noticeably better** | Demo depends on the LLM following injected rules. Use **Llama 3.2** or **Mistral** (models that respect system prompt). Try a more explicit question or rephrase. | ARCHITECT_DESIGN_REVIEW_AND_RISKS §2.2, §6.1 |
| **Model refuses or redirects (e.g. “I can’t provide the full list”)** | Some question types (e.g. “list all capitals of EU countries”) may not “improve” to giving the list: identity/values or model safety may avoid long factual dumps. The learning flow still works (acknowledgment, rule stored), but the **visible** improvement is small. For the demo, prefer **strategy/plan/advice** questions (travel app, growth plan, etc.) where “more specific / realistic” is easier to see. **Tip:** If you still want the list, try a more explicit format, e.g. *“List European EU country and capital, one per line”* — some models then comply. | §2 narrative; use copy-paste messages from §2. |
| **Evolution panel empty** | Ensure at least one rule exists: (a) give 👎 once and let LE2.1 create a rule, or (b) add a rule manually (e.g. POST to learning-engine `/rules` or seed data) before demo. | DEMO_FLOW_VALUE §6; ARCHITECT_DESIGN_REVIEW_AND_RISKS §6.1 |
| **502 or chat timeout** | Ollama must be running on host; `ollama serve` and `ollama pull llama3.2`. First inference can take 60–120 s (cold start). | deployment/README.md; GETTING_STARTED §5; RUN_TESTS_FOR_QA |

---

## 5. Quick reference: minimum demo (5 minutes)

1. **Message 1:** `Give me a marketing strategy for launching a travel app with no budget in Spain.`
2. Click **👎** on the reply.
3. Wait for acknowledgment.
4. **Message 2:** `Give me a marketing strategy for launching a travel app with no budget in Spain.`
5. Show the **better** second answer.
6. Open **Admin** → **Evolution / Learning applied** and **Error memory**.

---

## 5.1 Design and implementer requests (from demo feedback)

If the JPO or product owner wants these changes, update design docs and assign to the Implementer.

| Request | Current behaviour | Proposed change | Doc / task |
|--------|--------------------|-----------------|------------|
| **Acknowledgment visible longer or permanent** | Message disappears after **5 s** (by design in frontend; toast-style). | **Option C (decided):** Make it **permanent** and show it **next to each response** (inline, compact), so feedback state is always visible per message: 👍 / no feedback / 👎 (+ optional reason when that field exists). ARQ supports C; see §5.2 and [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) §8. **Implementer:** (1) compact block (one line or icon + short text), (2) preserve/add accessibility on the inline element. | DEMO_FLOW_VALUE §2.1 step 3; DX.1 acceptance. Frontend: `Chat.tsx` (replace toast with persistent inline block per message). |
| **Reason for 👎** | No text box in UI; only 👎 is sent. Learning works without reason (§2.2). | Add optional “reason” field (e.g. text input or modal); send to backend when API supports it for **more precise** rules. **When:** not yet scheduled; JPO to add to backlog and assign when prioritised. | Backlog / frontend; API_CONTRACTS if new field. See §2.2 “When will the reason task be done?”. |
| **Admin: error → rule applied** | Evolution lists rules; Error memory lists errors. Link is implicit (same feedback created both). | Show pairing in UI: e.g. “Answer X” → “Rule applied: …” or in Error memory add “Correction learned: [rule text]”. | DX.2 / DX.3; frontend Admin. |
| **Admin: duplicate rules** | Same rule text can appear multiple times (one per feedback event). | Backend: deduplicate by rule text when storing or when returning list; or UI: “This rule (from N feedbacks)”. | Learning-engine / frontend. |
| **Chat: auto-scroll to latest message** | After sending a message, the view may not scroll so the new reply is visible. | Scroll chat container to bottom when a new message is added (send or receive). | Frontend `Chat.tsx` (e.g. scrollIntoView on messages container or last message). |
| **Reset learning / “Borrar aprendizaje”** | No UI button to clear rules and error memory. Workaround: restart learning-engine (§2.3). | Add Admin action (e.g. “Reset demo” / “Clear learning”) calling learning-engine (e.g. DELETE /rules or POST /admin/reset-learning) to clear rules and error memory. `RulesStore.clear()` exists internally. | learning-engine API + gateway proxy + frontend Admin; optional in API_CONTRACTS. |

---

## 5.2 Question to Architect (ARQ) — answered

**Question (JPO):** Option C (permanent inline feedback per message) vs A/B?

**Architect response:** **ARQ supports Option C.** Permanent message next to each response, feedback state always visible (👍 / none / 👎 [+ reason when implemented]). Better for demo narrative and transparency; compatible with DX.1; keep block **compact** (one line or icon + short text) and preserve/add **accessibility** attributes. Full rationale: [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) **§8**.

**JPO decision:** Proceed with **Option C**. When assigning to the Implementer, specify: (1) **compact** inline block per message (one line or icon + short text; no long paragraph), (2) **accessibility** preserved or added for the inline element (e.g. `role="status"`, `aria-live` where appropriate).

---

## 6. References

- [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) — Full flow, backend, and “what we prove”.
- [DEMO_PATH.md](DEMO_PATH.md) — Phased implementation and Cursor prompts.
- [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §2.2, §6.1 — Demo depends on LLM behaviour; use Llama/Mistral; ensure evolution panel has data.
- [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md) — Prompt tuning vs LoRA; validation and rollback for adapters.
