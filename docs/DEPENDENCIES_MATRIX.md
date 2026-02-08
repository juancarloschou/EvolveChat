# Dependencies Matrix

Supporting document for planning and CI/CD.

## Module dependencies (build/runtime)

| Module | Depends on | Used by |
|--------|------------|---------|
| frontend | api-gateway (API) | — |
| api-gateway | orchestrator, memory-engine, learning-engine (admin: evolution, learning-errors), Auth | frontend |
| orchestrator | llm-runtime, memory-engine, learning-engine (GET /rules for O2.3) | api-gateway |
| llm-runtime | (GPU, model files) | orchestrator, learning-engine |
| memory-engine | MongoDB, SQL, (vector DB) | orchestrator, learning-engine |
| learning-engine | memory-engine, (orchestrator for triggers) | orchestrator (feedback), llm-runtime (adapters) |
| deployment | all modules | — |

## Epic / Story dependencies

- **Epic 1 (Chat):** Needs frontend, api-gateway, llm-runtime; then memory-engine for US1.2.
- **Epic 2 (Memory):** Needs api-gateway + MongoDB (US2.1); then vector + LLM (US2.2); then SQL (US2.3).
- **Epic 3 (Learning):** Needs frontend + orchestrator (US3.1); memory + learning (US3.2); llm-runtime + learning (US3.3); orchestrator (US3.4).
- **Epic 4 (Identity/emotions):** Needs memory (US4.1); orchestrator + llm (US4.2); learning (US4.3).
- **Epic 5 (Admin):** Needs frontend + memory (US5.1); learning (US5.2); llm + learning (US5.3).
- **Epic 6 (Deploy):** Needs all modules containerised; then CI/CD; then Compose/K8s.

## CI/CD order suggestion

1. Build and test: memory-engine, llm-runtime (optional in CI), learning-engine, orchestrator, api-gateway, frontend.
2. Integration tests: api-gateway + orchestrator + (mock or real) llm + memory.
3. Deploy: build images → push → deploy via Compose or K8s.

## Build order for demo (pragmatic)

Implement in this order so each step has its dependencies ready and you can test end-to-end early:

| Order | What to build | Why |
|-------|----------------|-----|
| 1 | **LLM reachable** | Ollama running locally; Orchestrator will call it. No code in repo needed if using Ollama as-is. |
| 2 | **Orchestrator** | POST /chat that calls Ollama (or mock), returns response. Minimal prompt, no memory yet. |
| 3 | **API Gateway** | POST /chat, POST /feedback, GET /health; forwards to Orchestrator. |
| 4 | **Frontend** | Chat UI calling API Gateway. **First E2E:** type message → see reply. |
| 5 | **Memory (episodic + identity)** | MongoDB collections + PostgreSQL identity table; Orchestrator reads/writes. |
| 6 | **Orchestrator + memory** | Retrieve last N turns, append turn, load identity into prompt. **E2E with memory.** |
| 7 | **Feedback** | Frontend 👍/👎 → Gateway → Orchestrator → persist feedback. |
| 8 | **Learning (prompt tuning)** | Orchestrator reads prompt rules (e.g. from DB or file), injects into prompt. |
| 9 | **Admin** | History + stats endpoints and simple dashboard. |
| 10 | **Docker + Compose** | All services containerised; one command runs demo. |
| 11 | **LoRA (optional for demo)** | Learning Engine builds examples + one training run; LLM loads adapter. |

This order is reflected in `docs/DEMO_PATH.md` with step-by-step Cursor prompts.

## Build order status (vs current progress)

As progress is made, this table shows which steps are **Done** (source: [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1). JPO / Documentation Agent update when status changes.

| Order | What to build | Status (example) |
|-------|----------------|------------------|
| 1 | LLM reachable | ✅ Done (Ollama / L1.1) |
| 2 | Orchestrator (chat, no memory) | ✅ Done (O1.1) |
| 3 | API Gateway | ✅ Done (G1.1, G1.2, G1.3) |
| 4 | Frontend chat | ✅ Done (F1.1, F1.2) |
| 5 | Memory (episodic + identity) | ✅ Done (M1.1, M1.2, M1.3) |
| 6 | Orchestrator + memory + identity/values | ✅ Done (O1.2, O2.1, O2.2) |
| 7 | Feedback | ✅ Done (F2.1, G1.2, orchestrator feedback) |
| 8 | Learning (prompt tuning) | ✅ LE2.2 ✅; O2.3 ✅ Done (2026-02-06). |
| 9 | Admin | ✅ Done (G2.1, G2.2, G2.3, F2.2) |
| 10 | Docker + Compose | ✅ Done (D1.1, D1.2) |
| 11 | LoRA (optional) | ☐ Pending (LE2.3, L2.1, F2.3) |

**Next focus:** Step 8 (prompt tuning) or integration tests (IT1.x, IT2.x). See [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) and IMPLEMENTER_ASSIGNMENTS for current batch and suggested next steps.
