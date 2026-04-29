# API Contracts (High Level)

Supporting document for integration between Frontend, API Gateway, and Orchestrator.

## API Gateway (public)

Base URL: e.g. `https://api.example.com/v1` or `http://localhost:5000/v1`

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/chat` | Send user message; return assistant response (and optional session id) |
| POST | `/feedback` | Submit feedback (e.g. 👍/👎) for a message/session |
| GET | `/memory/history` | Get conversation history for current user/session (admin or user) |
| GET | `/identity` | Get current bot identity (name, mission, tone) for UI |
| GET | `/admin/stats` | Usage and feedback statistics (US1.3) |
| GET | `/admin/sessions` | List recent sessions (US5.1) |
| GET | `/admin/errors` | List negative feedback for admin (US5.2 / G2.3) |
| GET | `/health` | Health check for load balancer/CI |
| POST | `/twin/events` | Ingest batched work events (Epic 7). Body: `user_id`, `events[]`, optional `idempotency_key`. Headers: optional `X-Twin-Api-Key` (when gateway/orchestrator requires it), optional `Idempotency-Key`. |
| GET | `/admin/work-events` | Admin: recent work events. Query: `user_id` (default `default`), `limit` (1–500). |
| GET | `/admin/twin-settings` | Admin: `{ user_id, capture_enabled }`. Query: `user_id`. |
| PUT | `/admin/twin-settings` | Admin: body `{ user_id, capture_enabled }` — update consent. |

All except `/health` should be authenticated (e.g. JWT). Rate limiting applies.

## Orchestrator (internal)

Called by API Gateway; not necessarily exposed to internet.

| Responsibility | Input | Output |
|-----------------|--------|--------|
| Chat | User message, session id, user id | Assistant message, optional emotional state |
| Store turn | Message pair, session id | Stored in Memory Engine |
| Process feedback | Message/session id, positive/negative | Log to Learning Engine, optional prompt update |

Exact REST or gRPC is defined in `orchestrator/` and `api-gateway/` (OpenAPI/spec).

## LLM Runtime (internal)

- **Inference:** Receive prompt (and optional adapter version); return generated text and optional confidence.
- **Adapters:** Load LoRA by version; list available versions.

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/generate` | Body: `prompt`, optional `model`, `max_tokens`, `temperature`, `adapter_version` (reserved for LoRA bundles). |
| GET | `/adapters` | Lists subfolders of `ADAPTERS_DIR` that contain `manifest.json` (LE2.3 / US5.3). |

Details in `llm-runtime/` (e.g. OpenAI-compatible or custom API).

## Learning Engine (internal — LE2.2, O2.3, LE2.1, DX.3)

Called by Orchestrator; admin data proxied by api-gateway (GET /v1/admin/evolution, GET /v1/admin/learning-errors).

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/rules` | Return current prompt tuning rules (list of strings) for Orchestrator to inject into system prompt. |
| POST | `/rules` | (Optional) Add one rule (body: `{"rule": "string"}`). Demo and tests. |
| POST | `/training-examples` | Store training example from negative feedback (LE2.1). Body: `input_context`, `wrong_output`, `desired_output`. Also stores error memory entry (DX.3). |
| GET | `/learning/errors` | Return error memory for admin (DX.3): `{ "errors": [ { "problem_signature", "mistake", "correction", "learned", "ts" }, ... ] }`. Query: `limit`. |
| GET | `/evolution` | Return `{ "rules": [...], "rules_count": N }` for admin (DX.2). |
| GET | `/health` | Health check. |

**GET /rules response (200):** `{ "rules": ["rule1", "rule2", ...] }`. Orchestrator appends these to the system prompt (O2.3). If Learning Engine is unavailable, Orchestrator uses an empty list (graceful degradation). **DX.3:** When POST /training-examples is called (orchestrator on 👎), learning-engine stores an error signature and exposes it via GET /learning/errors; api-gateway exposes GET /v1/admin/learning-errors; admin UI shows "Error memory" in the Evolution section.

## Data formats (exact schemas for implementation)

All request/response bodies are JSON. Use these schemas so Frontend, API Gateway, and Orchestrator stay aligned.

### POST /twin/events

**Request:**
```json
{
  "user_id": "string, optional, default \"default\" — operator scope for twin",
  "events": [
    {
      "type": "string, e.g. code_save | git_branch",
      "source": "string, e.g. vscode",
      "payload": { "object": "small metadata only; no secrets" },
      "ts": "string, optional ISO 8601",
      "client_event_id": "string, optional dedupe id"
    }
  ],
  "idempotency_key": "string, optional; also accepted as header Idempotency-Key"
}
```

**Capture allowlist (TCI.1):** only these `events[].payload` keys are accepted for persistence:
`file`, `language`, `framework`, `branch`, `commit`, `command_category`, `outcome`, `duration_ms`, `retry_count`, `project`, `action`, `feature`.
Non-allowlisted keys are stripped before forwarding/persistence.

**Secret sanitizer (TCI.2):** token-like values are redacted (`[REDACTED_SECRET]`) before persistence.

**Response (200):** Orchestrator/Memory result JSON including stable status metadata:

```json
{
  "received": true,
  "inserted": 3,
  "idempotent": false,
  "status_code": "accepted",
  "status_message": "Twin events received and stored. Procedural hints will refresh."
}
```

Possible `status_code` values (T7R.2 contract):
- `accepted`
- `ignored_capture_disabled` (includes `ignored: true`; capture is OFF for this `user_id`)
- `idempotent` (retry already processed; additional machine code beyond the three core outcomes)
- `unauthorized` appears only on **401** responses (see below), not on 200 bodies.

**Response (200, capture disabled):** Same envelope; `inserted` is typically `0`:

```json
{
  "received": true,
  "inserted": 0,
  "ignored": true,
  "idempotent": false,
  "status_code": "ignored_capture_disabled",
  "status_message": "Twin capture is disabled. Events were ignored.",
  "reason": "ignored_capture_disabled"
}
```

**Response (401):** When `TWIN_INGEST_API_KEY` is set and `X-Twin-Api-Key` does not match. Detail includes:

```json
{
  "detail": {
    "status_code": "unauthorized",
    "status_message": "Twin ingest rejected: invalid API key.",
    "reason": "invalid_api_key"
  }
}
```

### POST /chat

**Request:**
```json
{
  "message": "string, required, user text",
  "session_id": "string, optional for first message; client generates UUID if absent",
  "user_id": "string, optional — same id as twin ingest for procedural context (default internal operator id)"
}
```

**Response (200):**
```json
{
  "response": "string, assistant reply",
  "session_id": "string, echo or new; client must send this on next message",
  "message_id": "string, optional, id of this assistant message (for feedback)"
}
```

**Error (4xx/5xx):** `{ "error": "string", "code": "string" }`

### POST /feedback

**Request:**
```json
{
  "session_id": "string, required",
  "message_id": "string, required, the assistant message this feedback refers to",
  "positive": "boolean, required, true = 👍, false = 👎"
}
```

**Response (202 Accepted):** `{}` or `{ "received": true }`

### GET /memory/history

**Query:** `?session_id=...` (required for user history) or `?user_id=...` (admin, optional).

**Response (200):**
```json
{
  "session_id": "string",
  "messages": [
    { "role": "user" | "assistant", "content": "string", "id": "string", "feedback": "positive" | "negative" | null }
  ]
}
```

### GET /identity

**Exposed by:** Memory Engine (orchestrator calls it to load identity into system prompt). API Gateway may proxy to Memory Engine for UI.

**Response (200):**
```json
{
  "name": "string",
  "mission": "string",
  "tone": "string",
  "personality_traits": ["string"],
  "evolution_version": "string"
}
```

### GET /admin/errors

**Query:** `?limit=100` (optional, 1–500, default 100).

**Response (200):** Array of negative feedback items:
```json
[
  {
    "sessionId": "string",
    "messageId": "string",
    "positive": false,
    "ts": "string, ISO 8601 timestamp"
  }
]
```

**Error (502):** Memory Engine unavailable.

### GET /health

**Response (200):** `{ "status": "healthy", "services": { "orchestrator": "up" } }`

---

## Memory Engine (internal — Epic 7 twin)

Orchestrator calls these directly. Gateway admin proxies where noted above.

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/twin/work-events/batch` | Body: `user_id`, `events[]`, optional `idempotency_key`. Persists events; may refresh procedural hints. |
| GET | `/admin/work-events` | Query: `user_id`, `limit`. List recent work events. |
| GET | `/twin/settings` | Query: `user_id`. Returns `{ user_id, capture_enabled }`. |
| PUT | `/twin/settings` | Body: `user_id`, `capture_enabled`. |
| GET | `/twin/procedural` | Query: `user_id`. Returns procedural hint summary + stats. |
| POST | `/twin/procedural/refresh` | Query: `user_id`. Recompute aggregates. |

---

**Twin core notes (TCI.5 + TCI.7):**
- Procedural aggregation is deterministic and versioned (`aggregation_version`, `evidence_threshold` in procedural documents).
- Persisted events include `reward_score` (bounded `[-1, +1]`) and `reward_formula_id` (currently **`twin_reward_v1`**: outcome + retry proxy; see `memory-engine/twin/store.py`) for auditability.
- **Architect versioning rule (2026-04-24):** `reward_formula_id` is immutable per stored event — consumers (analytics, learning-engine) must not reinterpret old rows under new rules. Any change to inputs or weights requires a **new** id (e.g. `twin_reward_v2`) and contract/doc updates; see `FUNCIONAL_TWIN_IA_CORE.md` §10.2 for the planned richer blend (v2 target).

Each module README or OpenAPI spec should keep these schemas in sync when changing contracts.
