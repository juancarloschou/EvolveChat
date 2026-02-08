# Deployment — Development Instructions

- **Demo in one command (D2.2):** Prerequisite: Ollama on host (`ollama serve`, `ollama pull <model>`). Then from repo root: `cd deployment && docker-compose up --build`. See [README.md](README.md) for URLs and troubleshooting.
- **Secrets:** Never commit `.env` or real connection strings; use `env.example` as template.
- **Images:** Tag with version or git sha for reproducibility; use a single registry (e.g. Azure ACR or Docker Hub).
- **Order:** Start DB and vector store first, then Memory/LLM, then Orchestrator, then API Gateway, then Frontend (or as defined in Compose).
- **CI:** Run unit tests per module; optional integration test against Compose stack.
- **Health:** All services should expose `/health` or equivalent for Compose/K8s probes.
