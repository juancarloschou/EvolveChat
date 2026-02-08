# Demo Timeline — 2 Weeks

Functional demo schedule for EvolveChat PMV.

## Week 1

| Focus | Tasks | Deliverable |
|-------|--------|-------------|
| Frontend | Chat UI in React, call to API | Basic chat in browser |
| API Gateway | Endpoints: chat, feedback, health | API ready for frontend |
| Memory | Episodic storage (MongoDB), store conversation | Conversations persisted |
| Docker | Dockerfile per module; optional Compose | Images buildable / stack runnable |
| Identity | Table/model for identity (mission, tone, traits) | Initial identity in DB |

**End of Week 1:** User can chat, messages are stored, and basic identity exists in the system.

---

## Week 2

| Focus | Tasks | Deliverable |
|-------|--------|-------------|
| Feedback | Capture 👍/👎 in frontend and Orchestrator | Feedback logged and usable |
| LoRA | Generate training example from error; first LoRA run (8 GB GPU) | First adapter trained |
| Prompt tuning | Orchestrator injects corrective prompt rules | Immediate correction without weight change |
| Identity & values | Apply moral filters and values in Orchestrator/LLM | Responses aligned with values |
| Emotions | Basic emotional state (e.g. confidence, doubt) in responses | Functional emotions in UX |
| Admin | Conversation history view; error/feedback dashboard | Simple admin views |
| Vector DB | Index important excerpts (Qdrant/FAISS) | Vector search available |
| CI/CD | Pipeline build + test; Compose or local K8s | Demo runs in one command |

**End of Week 2:** Chat with initial learning (prompt + LoRA), identity and emotions, admin dashboard, and local deployment.

---

## Dependencies Between Weeks

- Week 2 LoRA depends on Week 1 feedback and memory.
- Week 2 admin depends on Week 1 memory and Week 2 learning/feedback.
- Docker/CI in Week 1 enables stable Week 2 integration testing.

---

## Status vs plan (as of 2026-02-07)

| Week | Plan | Status |
|------|------|--------|
| **Week 1** | Chat, Gateway, Memory, Docker, Identity | ✅ Done (F1.x, G1.x, O1.x, L1.1, M1.x, D1.x, **IT1.1–IT1.3** — QA run 2026-02-07, 9 ITs passed). |
| **Week 2** | Feedback, LoRA, prompt tuning, identity/values, emotions, admin, vector, CI/CD | **Core done:** Identity & values (O2.1, O2.2) ✅; Admin (F2.2, G2.3) ✅; Prompt tuning (LE2.2, O2.3) ✅; Emotions (O2.4) ✅; LE2.1, D2.1, D2.2 ✅; IT2.1–IT2.4 ✅; DX.1–DX.3 ✅. Optional pending: LoRA (LE2.3, L2.1), vector (M2.1), F2.3. |

**Next suggested:** **LE2.3** assigned (optional — LoRA training script). Optional order: LE2.3 → L2.1 → F2.3 → M2.1. See [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) and [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md).
