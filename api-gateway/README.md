# API Gateway — EvolveChat

ASP.NET Core service: auth, routing, rate limiting, logging. Single entry point for the frontend.

## Role

- Expose REST endpoints: `/chat`, `/feedback`, `/memory/history`, `/identity`, `/health`, `/admin/stats`, `/admin/sessions`, `/admin/errors`.
- Authenticate requests (JWT); optional API key for internal clients.
- Rate limiting per user/IP.
- Forward requests to Orchestrator; call Memory Engine or Orchestrator for identity/history as designed.
- Structured logging and correlation IDs.

## Stack

- **ASP.NET Core** 8
- **Auth:** JWT Bearer
- **HTTP client:** IHttpClientFactory to Orchestrator
- **Logging:** ILogger + structured (e.g. Serilog)

## Structure (to be created)

```
api-gateway/
├── Controllers/     # ChatController, FeedbackController, MemoryController, IdentityController
├── Services/        # OrchestratorClient, etc.
├── Middleware/      # Auth, rate limit, correlation ID
├── Program.cs
├── appsettings.json
├── Dockerfile
└── README.md (this file)
```

## Backlog

- **Epic 1:** Support chat and admin stats (US1.1, US1.3)
- **Epic 2:** Persistence delegated to Orchestrator/Memory (US2.1)
- **Epic 6:** Containerised (US6.1)

## Commands (placeholder)

```bash
dotnet restore
dotnet build
dotnet run
dotnet test
```

## Config

- Orchestrator base URL, JWT settings, rate limit values via `appsettings.json` or environment.

## Docs

- [API contracts](../docs/API_CONTRACTS.md)
- [Architecture](../docs/ARCHITECTURE.md)
