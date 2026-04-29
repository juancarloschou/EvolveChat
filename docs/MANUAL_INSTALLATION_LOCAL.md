# EvolveChat — Local Installation Manual

This guide is for running EvolveChat locally on one machine for demo or development.

## 1. Prerequisites

- Docker Desktop (Windows/Linux)
- Python 3.10+
- Node.js 18+
- .NET 8 SDK
- Ollama installed on host

Recommended hardware:

- 8 GB VRAM GPU (minimum practical baseline)
- 32-64 GB RAM

## 2. Clone the repository

```bash
git clone <repo-url> EvolveChat
cd EvolveChat
```

## 3. Configure environment

1. Copy template env:
   - `deployment/env.example` -> your local env file (or use shell environment variables).
2. Confirm key variables for local stack:
   - LLM/Ollama base URL in deployment config
   - Optional `TWIN_INGEST_API_KEY` (empty means no twin ingest auth)

## 4. Start Ollama on host

```bash
ollama serve
ollama pull llama3.2
```

Keep Ollama running while using chat/integration tests.

## 5. Start full stack

```bash
cd deployment
docker-compose up --build
```

Main local endpoints:

- Frontend: `http://localhost:3000`
- API Gateway: `http://localhost:8080`
- Health: `http://localhost:8080/health`

## 6. Validate installation

Quick checks:

1. Open `http://localhost:3000`.
2. Send one chat message.
3. Call health endpoint and confirm `200`.
4. In Admin, toggle Twin capture and verify settings persist.

## 7. Run integration tests (including IT7)

From repo root (with stack up):

```bash
cd deployment/tests
pip install -r requirements.txt
python -m pytest -v
```

Twin tests only:

```bash
python -m pytest it7_twin_v2.py -v -rs
```

To force IT7.3 unauthorized branch:

- Set a non-empty `TWIN_INGEST_API_KEY` in orchestrator config.
- Run with:

```bash
TWIN_REQUIRE_AUTH_TEST=1 python -m pytest it7_twin_v2.py -v -rs
```

## 8. Common issues

- `502` on chat: Ollama not running or model not pulled.
- `connection refused`: stack not fully up; wait and recheck health.
- IT7.3 skipped: expected unless auth test flag + ingest API key are enabled.

## 9. Related docs

- `docs/GETTING_STARTED.md`
- `deployment/README.md`
- `deployment/tests/README.md`
- `docs/RUN_TESTS_FOR_QA.md`
