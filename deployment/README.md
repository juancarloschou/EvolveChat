# Deployment — EvolveChat

Docker, Docker Compose, optional Kubernetes and Azure scripts for local and production.

## Demo in one command (D2.2)

### Windows host (Docker)

For `docker-compose` on Windows you need a running Docker engine. The usual path is **Docker Desktop** (install from Docker; start it before `docker-compose up`). Alternatives: **Docker Engine inside WSL2**, or another setup that exposes the `docker` CLI to your shell.

**Human checklist:** (1) Start Docker Desktop (or your Docker engine). (2) Wait until Docker reports “running”. (3) In a terminal: `cd deployment` then `docker-compose up --build`. (4) In another terminal, run integration tests from `deployment/tests/` (see [tests/README.md](tests/README.md)) with `GATEWAY_URL=http://localhost:8080` unless you mapped ports differently.

**Prerequisite:** Run **Ollama on the host** (not in Docker):

```bash
ollama serve
ollama pull llama3.2
```

**Then start the full demo stack:**

```bash
cd deployment
docker-compose up --build
```

One command = MongoDB, Postgres, memory-engine, learning-engine, llm-runtime, orchestrator, api-gateway, frontend. Open **http://localhost:3000** for the chat UI. Only Ollama runs on the host; llm-runtime in Compose proxies to it. See "One-command run" and "Troubleshooting 502" below for details.

## Role

- **Dockerfiles:** One per module (frontend, api-gateway, orchestrator, llm-runtime, memory-engine, learning-engine) or documented in each module.
- **Docker Compose:** Run full stack locally (DB, services, optional GPU for LLM).
- **CI/CD:** Pipeline (e.g. GitHub Actions / Azure DevOps) for build, test, and optional deploy.
- **K8s/Azure:** Optional manifests and scripts for staging/production.

## Structure

```
deployment/
├── docker-compose.yml   # Full stack (D1.2, D2.2)
├── env.example          # Template for .env (optional overrides)
├── scripts/             # Start/stop, migrations, health checks
├── tests/               # Integration tests (IT1.x, IT2.x)
├── k8s/                 # Optional: manifests
├── azure/               # Optional: ARM/Bicep or Terraform
├── CI-CD.md             # Pipeline description
├── INSTRUCTIONS.md      # Dev instructions
└── README.md (this file)
```

## Twin IA — local model baseline (LM3.1–LM3.3)

Reproducible host profiling, model shortlist, and Ollama benchmark gate:

- **LM3.1:** [scripts/Profile-TwinHostHardware.ps1](scripts/Profile-TwinHostHardware.ps1) (PowerShell; CPU, RAM, GPU / `nvidia-smi` when available).
- **LM3.2:** [../llm-runtime/docs/MODEL_MATRIX_LOCAL_UNDER_10B.md](../llm-runtime/docs/MODEL_MATRIX_LOCAL_UNDER_10B.md).
- **LM3.3:** [docs/OLLAMA_BENCHMARK_GATE.md](docs/OLLAMA_BENCHMARK_GATE.md).

## Backlog

- **Epic 6:** US6.1 (Docker), US6.2 (CI/CD), US6.3 (Compose/local K8s)

## Stack architecture (for QA / testing)

When you run `docker-compose up --build`, services start in this order:

1. **Databases (no app dependency):** `mongodb`, `postgres` — both have **healthchecks**. Compose waits until they report healthy before starting services that depend on them.
2. **Memory & Learning:** `memory-engine` (depends on MongoDB + Postgres **healthy**), `learning-engine` (no DB). `llm-runtime` (no DB; proxies to Ollama on host).
3. **Orchestrator:** Depends on `llm-runtime`, `memory-engine`, `learning-engine`.
4. **API Gateway:** Depends on `orchestrator`.
5. **Frontend:** Depends on `api-gateway`.

**Data flow (simplified):** User → Frontend (port 3000) → API Gateway (8080) → Orchestrator (8000) → LLM Runtime (Ollama proxy) + Memory Engine (5001) + Learning Engine (5002). Memory Engine uses MongoDB (episodic turns) and PostgreSQL (identity). See [ARCHITECTURE.md](../docs/ARCHITECTURE.md) for the full system view.

**If memory-engine exits with "Connection refused":** Postgres was not yet accepting connections. The compose file uses `depends_on` with `condition: service_healthy` for postgres and mongodb so memory-engine only starts after they are ready. If you still see this, run `docker-compose up --build` again (first run can be slow while Postgres initializes).

## One-command run (D1.2, D2.2 — full stack)

Same as "Demo in one command" above. **Prerequisite:** Run **Ollama on the host** (Docker containers do not start Ollama). Example:

```bash
ollama serve    # if not already running
ollama pull llama3.2
```

Then, from repo root:

```bash
cd deployment
docker-compose up --build
```

**One command** = full stack (MongoDB, Postgres, memory-engine, learning-engine, llm-runtime, orchestrator, api-gateway, frontend). Only Ollama runs outside Compose on the host. The llm-runtime service proxies to Ollama at `http://host.docker.internal:11434` (configured in docker-compose.yml; on Linux, `extra_hosts: host.docker.internal:host-gateway` is used so the container can reach the host).

**URLs:**

| Service          | URL                          |
|------------------|------------------------------|
| Frontend         | http://localhost:3000         |
| API Gateway      | http://localhost:8080         |
| Orchestrator     | http://localhost:8000        |
| Memory Engine    | http://localhost:5001        |
| Learning Engine  | http://localhost:5002        |
| LLM Runtime      | http://localhost:8081 (Ollama proxy) |

Optional: copy `env.example` to `.env` in `deployment/` to override e.g. `OLLAMA_MODEL`. MongoDB and Postgres are started by Compose with default credentials.

## Running integration tests (IT1.x, IT2.x)

**For the integration tests that call chat (IT1.1, IT1.2, IT2.1, IT2.2, IT2.4) to pass**, you must:

1. **Start Ollama on the host** (before or while the stack is up):
   ```bash
   ollama serve
   ollama pull llama3.2   # or the model in OLLAMA_MODEL (default: llama3.2)
   ```
2. **Start the stack:** from `deployment/`, run `docker-compose up --build` (or `-d` for detached).
3. **Run pytest** from `deployment/tests/`:
   ```bash
   cd deployment/tests
   pip install -r requirements.txt
   python -m pytest it1_chat_and_health.py it2_feedback_prompt_admin_stack.py -v --tb=short
   ```

If Ollama is not running on the host, chat requests will return **502** (orchestrator → llm-runtime → Ollama). See [RUN_TESTS_FOR_QA.md](../docs/RUN_TESTS_FOR_QA.md) §4 and the "Troubleshooting 502" section below.

## Troubleshooting 502 (orchestrator → LLM chain)

When the gateway returns **502** with "Orchestrator unavailable: Response status code does not indicate success: 502 (Bad Gateway)", the failure is in the chain **Orchestrator → llm-runtime → Ollama (host)**.

- **Ollama on host (required for chat):** On the host (not in Docker), run `ollama serve` and `ollama pull <model>`. Verify: `curl http://localhost:11434/api/tags`. If this fails, Ollama is not running and chat ITs will fail.
- **Orchestrator → llm-runtime:** llm-runtime exposes `GET /health`. From the host: `curl http://localhost:8081/health`. From inside the orchestrator container (if `curl` is available): `curl -s http://llm-runtime:8080/health`. Response `{"status":"healthy","ollama":"ok"}` means llm-runtime can reach Ollama.
- **llm-runtime → Ollama:** From the host: `curl http://localhost:11434/api/tags`. From the llm-runtime container: `docker compose exec llm-runtime curl -s http://host.docker.internal:11434/api/tags`. If this fails, check firewall or Docker networking (`host.docker.internal` / `host-gateway` on Linux).
- **Logs:** When sending a chat request, run `docker compose -f deployment/docker-compose.yml logs orchestrator llm-runtime --tail=50` to see whether the 502 is from the orchestrator proxying or from llm-runtime’s response.

Full checklist: [RUN_TESTS_FOR_QA.md](../docs/RUN_TESTS_FOR_QA.md) §4 — "Instructions for ARQ".

## GPU (local)

- Use `deploy` with GPU support (e.g. `runtime: nvidia` in Compose or K8s device plugin).
- LLM Runtime container needs access to GPU for inference and optional LoRA training.

## Docs

- [Getting started](../docs/GETTING_STARTED.md)
- [Dependencies matrix](../docs/DEPENDENCIES_MATRIX.md)
- [Cronograma demo](../docs/CRONOGRAMA_DEMO.md)
