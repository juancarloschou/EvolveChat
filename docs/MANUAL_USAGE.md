# EvolveChat — User Manual

This guide explains how to use EvolveChat in day-to-day operation as an operator and as an admin.

## 1. What EvolveChat does

EvolveChat is a chat assistant that improves through feedback and, in Twin mode, can use operator-local work signals to adjust style and recommendations.

Current practical value:

- Chat with session memory.
- Feedback loop (thumbs up/down).
- Admin visibility (stats, errors, twin settings, work events).
- Procedural hints when Twin capture is enabled.

## 2. Access points

- Chat UI: `http://localhost:3000`
- API Gateway (for integrators): `http://localhost:8080`

## 3. Chat usage

1. Open the chat page.
2. Ask your question.
3. Review the response.
4. Provide feedback with 👍 or 👎.
5. Ask a follow-up or repeat the same question to check improvement.

Tips:

- Keep one session for continuity.
- Use clear prompts for better results.
- Use repeated prompts to compare before/after behavior after feedback.

## 4. Feedback loop (what to expect)

- 👍 marks a response as useful.
- 👎 marks a response as improvable.
- Admin and learning views should reflect ongoing feedback history.
- Improvements are usually visible in response style, specificity, and consistency.

## 5. Twin controls (Admin)

In Admin:

- Toggle `capture_enabled` ON/OFF.
- Review work events timeline.
- Verify deterministic ingest outcomes:
  - `accepted`
  - `ignored_capture_disabled`
  - `idempotent`
  - `unauthorized` (when auth is enabled)

If capture is OFF, new events are ignored by design.

## 6. Privacy and operator control

- Capture is operator-controlled and can be disabled at any time.
- The Twin flow is metadata-first.
- Avoid sending secrets, credentials, or raw sensitive content in event payloads.

## 7. Troubleshooting (operator view)

- No response: check stack health at `GET /health`.
- Slow first response: warm model on Ollama (`ollama serve`, `ollama pull llama3.2`).
- Twin events ignored: verify capture toggle is ON.
- Unauthorized ingest: verify API key settings if twin auth is enabled.

## 8. Related docs

- `docs/GETTING_STARTED.md`
- `docs/DEMO_SCRIPT_MESSAGES.md`
- `docs/FUNCIONAL_TWIN_IA_CORE.md`
- `docs/QA_AND_TEST_PLAN.md`
