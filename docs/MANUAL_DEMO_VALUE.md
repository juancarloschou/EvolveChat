# EvolveChat — Demo Manual (Learning by Use)

This demo manual is optimized to show one key value: the assistant improves with usage feedback.

## 1. Demo goal

Show, in 10-15 minutes, that EvolveChat:

- receives feedback,
- stores learning signals,
- and improves the quality of subsequent responses.

## 2. Preconditions

- Stack up: `cd deployment && docker-compose up --build`
- Ollama running on host:
  - `ollama serve`
  - `ollama pull llama3.2`
- Frontend reachable at `http://localhost:3000`

Optional pre-check:

- Health endpoint returns 200 at `http://localhost:8080/health`.

## 3. Live script (copy-ready)

1. Ask:
   - `Give me a marketing strategy for launching a travel app with no budget in Spain.`
2. Wait for response.
3. Click 👎 on that response.
4. Ask the same question again.
5. Compare first and second answers.
6. Open Admin and show learning/evolution related evidence.

Presenter line:

`I intentionally marked a weak response as improvable, then asked again. The system reused that signal and adjusted the answer quality.`

## 4. What to show in Admin

- Twin capture status and settings.
- Work events (if Twin path is enabled in your run).
- Evidence-oriented sections related to learning/error memory.

## 5. Demo quality checklist

- Acknowledgment after 👎 is visible.
- Second answer is more concrete/relevant.
- No server errors during flow.
- Admin shows supporting data.

## 6. Known caveats

- If model behavior looks unchanged, try:
  - clearer prompt wording,
  - a model with stronger instruction following,
  - rerunning once with warmed model.
- If chat fails with 502, verify Ollama is running.

## 7. Optional “advanced” pass

Run Twin integration tests for objective evidence:

```bash
cd deployment/tests
python -m pytest it7_twin_v2.py -v -rs
```

Use this as QA support for sign-off, not as audience-facing demo content.

## 8. Related docs

- `docs/DEMO_SCRIPT_MESSAGES.md`
- `docs/DEMO_FLOW_VALUE.md`
- `docs/FUNCIONAL_TWIN_IA_CORE.md`
- `docs/QA_AND_TEST_PLAN.md`
