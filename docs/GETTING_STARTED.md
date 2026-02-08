# Getting Started — EvolveChat

Local setup to run the PMV demo (2-week target).

**Demo readiness (as of 2026-02-07):** The PMV demo is **ready to run**. All 7 PMV capability blocks are done (chat, memory, identity, values, prompt tuning, admin, emotions, integration tests). **How to run the demo:** see **[§5 below](#5-run-full-stack-with-docker-compose-one-command--d22)** and **[deployment/README.md](../deployment/README.md)** ("Demo in one command (D2.2)"). **What messages to type to show God's value (learning from error, evolution):** see **[docs/DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md)**.

## Prerequisites

- **OS:** Windows (WSL2) or Linux recommended for Docker and GPU.
- **GPU:** 8 GB VRAM (e.g. RTX 3070/4060) for LoRA and inference.
- **Runtime:** Node.js (frontend), .NET 8 (api-gateway), Python 3.10+ (orchestrator, memory-engine, learning-engine), Docker.
- **Data:** MongoDB, SQL (SQL Server or PostgreSQL), optional Qdrant/FAISS for vectors.

**Python:** Use **virtual environments** (venv) per module instead of the global Python. Step-by-step: [LOCAL_SETUP_PYTHON.md](LOCAL_SETUP_PYTHON.md).

## 1. Clone and open

```bash
git clone <repo-url> EvolveChat
cd EvolveChat
```

Open **EvolveChat** in Cursor/IDE (monorepo root).

## 2. Environment and config

- Copy `deployment/env.example` to `.env` (or per-module env files as documented in each module).
- Set:
  - API keys / URLs (if any cloud LLM).
  - MongoDB and SQL connection strings.
  - LLM endpoint (e.g. Ollama/vLLM local URL).

See `deployment/README.md` for full list.

## 3. Run dependencies (DB, optional vector store)

From repo root:

```bash
cd deployment
docker-compose up -d mongodb postgres  # and qdrant if used
```

Or use existing local MongoDB/PostgreSQL instances.

## 4. Run services (local dev)

Order suggested:

1. **Memory Engine** (if run as a service) or use direct DB from Orchestrator.
2. **LLM Runtime**: start Ollama/vLLM with chosen model (e.g. Mistral 7B quantized).
3. **Orchestrator**: `cd orchestrator && pip install -r requirements.txt && uvicorn main:app --reload`
4. **API Gateway**: `cd api-gateway && dotnet run`
5. **Frontend**: `cd frontend && npm install && npm run dev`

Exact commands may vary; check each module’s README.

## 5. Run full stack with Docker Compose (one command) — D2.2

1. **Run Ollama on the host** (containers do not start Ollama):
   ```bash
   ollama serve
   ollama pull llama3.2   # or your chosen model
   ```
2. **Start the full stack:**
   ```bash
   cd deployment
   docker-compose up --build
   ```
   This starts MongoDB, Postgres, memory-engine, llm-runtime (proxy to Ollama), orchestrator, api-gateway, and frontend. Open **http://localhost:3000** for the chat UI.

See `deployment/README.md` for URLs and GPU passthrough.

## 6. Verify

- Open frontend (e.g. http://localhost:3000).
- Send a chat message; confirm response from LLM.
- Send feedback (👍/👎); confirm it is stored (admin or DB).
- Check API Gateway and Orchestrator logs for errors.

**Integration tests (IT1.x, IT2.x):** Tests that use **chat** (IT1.1, IT1.2, IT2.1, IT2.2, IT2.4) require **Ollama running on the host** first (`ollama serve`, `ollama pull <model>`), then start the stack, then from `deployment/tests/`: `pip install -r requirements.txt` and `python -m pytest it1_chat_and_health.py it2_feedback_prompt_admin_stack.py -v`. If Ollama is not running, those tests will fail with 502. See [deployment/README.md](../deployment/README.md) ("Running integration tests") and [RUN_TESTS_FOR_QA.md](RUN_TESTS_FOR_QA.md) §4 for the full checklist and troubleshooting.

## 7. Next steps

- Implement Epics per [BACKLOG.md](BACKLOG.md).
- Run Learning Engine LoRA pipeline (see `learning-engine/README.md`).
- Configure CI/CD (see `deployment/CI-CD.md` or pipeline docs).

## Troubleshooting

- **GPU not used:** Ensure CUDA and PyTorch GPU build; check Ollama/vLLM GPU usage.
- **Connection refused:** Ensure Orchestrator and LLM URLs in config match running services.
- **DB errors:** Check connection strings and that MongoDB/PostgreSQL are running.
- **502 when using chat (orchestrator → LLM):** Ollama must be running on the host (`ollama serve`, `ollama pull <model>`). The stack’s llm-runtime proxies to `http://host.docker.internal:11434`. See [deployment/README.md](../deployment/README.md) "Troubleshooting 502" and [RUN_TESTS_FOR_QA.md](RUN_TESTS_FOR_QA.md) §4.