# API Gateway — Development Instructions

- **Language:** C#; code and comments in English.
- **Contracts:** Implement endpoints as in [docs/API_CONTRACTS.md](../docs/API_CONTRACTS.md); keep request/response DTOs consistent.
- **Orchestrator:** Use typed HTTP client; retries with Polly if needed; never log full message bodies (PII).
- **Secrets:** Connection strings and keys from configuration (env or Key Vault), never hardcoded.
- **Health:** `/health` should check Orchestrator (and optionally Memory) liveness.
