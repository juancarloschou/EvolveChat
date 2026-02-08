# EvolveChat — Design Principles

One-page principles for scalability, resilience, and safety. Use them when making trade-offs or reviewing agent output.

## 1. Scalability

- **Stateless services:** API Gateway and Orchestrator hold no session state; any instance can serve any request. Scale by adding replicas.
- **State in the right place:** Conversation and identity live in Memory (MongoDB/SQL); model and adapters in LLM runtime. No sticky sessions.
- **Async where it pays:** Feedback and learning can be fire-and-forget (queue or background); chat path stays synchronous for simplicity in PMV.

## 2. Resilience

- **Retries with backoff:** Calls to Orchestrator, LLM, and Memory should retry on transient failures (e.g. Polly in .NET, tenacity in Python).
- **Graceful degradation:** If LLM is down, return a clear message ("Assistant is temporarily unavailable"); if Memory is down, chat can still work without history for that request.
- **Health checks:** Every service exposes /health; orchestration (Compose/K8s) uses them for liveness and readiness.
- **No single point of failure in design:** Later, LLM and Memory can be replicated or multi-region; contracts already support it.

## 3. Security and safety

- **No secrets in code:** Use environment variables or a vault; reference `deployment/env.example` for required vars.
- **Input validation:** Validate and sanitise all incoming data (message length, session_id format, etc.); reject invalid input with 400.
- **Output safety:** Apply value filters and guardrails before returning assistant text to the user; do not learn from harmful feedback. Identity and fixed values are injected in the Orchestrator system prompt; a lightweight post-filter (blocklist/regex) can be applied to LLM output (see [ARCHITECTURE.md](ARCHITECTURE.md) §4 and §6).
- **Auditability:** Log enough (correlation id, session_id, no PII in logs) to trace errors and abuse; support future compliance.

## 4. Maintainability and agent-friendly design

- **Single source of truth:** Architecture and contracts live in `docs/`; code and APIs stay aligned with `docs/ARCHITECTURE.md` and `docs/API_CONTRACTS.md`.
- **Module boundaries:** Each folder has one responsibility; no business logic in the Gateway, no UI in the Orchestrator.
- **Testability:** Units test one module; integration tests cover chat, feedback, and memory flows so agents can verify after changes.
- **Demo shortcuts documented:** See "Demo simplifications" in ARCHITECTURE.md; shortcuts are explicit so we can replace them later without surprise.

## 5. Ethics and product

- **No AGI claims:** Product is an evolutive chatbot with memory and learning; we do not claim general intelligence or consciousness.
- **Values are fixed in PMV:** Identity and moral filters are not trainable from user content; they are configured and enforced.
- **Human in the loop:** Learning from feedback is designed so humans can review (e.g. admin dashboard) and roll back (e.g. LoRA version).

These principles underpin the backlog and the demo path; when in doubt, prefer simplicity for the demo and add complexity only when needed.
