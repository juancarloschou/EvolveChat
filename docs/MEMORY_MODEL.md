# Memory Model

Supporting document for Epic 2 and the Memory Engine.

## Types of memory

| Type | Purpose | Storage |
|------|---------|---------|
| **Episodic** | Per-user conversation history, turns, context | MongoDB |
| **Semantic** | Extracted knowledge, facts, general beliefs | SQL (e.g. PostgreSQL) |
| **Vector** | Embeddings for similarity search (RAG, retrieval) | Qdrant / FAISS |
| **Identity** | Bot identity: mission, tone, personality, values | SQL |
| **Procedural (Epic 7)** | Aggregated work patterns from local tooling (event type histograms, short summary text) | MongoDB (`procedural_hints`) |

## Episodic (conversations)

- One document (or equivalent) per conversation/session.
- Fields: `user_id`, `session_id`, `messages[]`, `feedback`, `timestamp`.
- Used by Orchestrator to build context for the next turn and by Learning Engine for training examples.

## Semantic and identity

- **Semantic:** Beliefs, propositions, domain, confidence; updated by Learning Engine.
- **Identity:** Name, mission, tone, personality traits, evolution_version; read by Orchestrator for every prompt.

## Vector store

- Index important excerpts from conversations and knowledge.
- Used for retrieval-augmented prompts (e.g. "similar past situations").
- Embeddings from same model as LLM or dedicated embedding model.

## Work events and procedural memory (Epic 7 — personal twin)

**Work events (`work_events` collection):** Append-only records from a trusted local agent (e.g. IDE extension). Typical fields: `user_id`, `type` (e.g. `code_save`, `git_branch`), `source` (e.g. `vscode`), `payload` (small JSON: file path basename, language id — **avoid secrets and full file bodies**), `ts`, `ingested_at`, optional `client_event_id` for deduplication. Twin ingest also persists **`reward_score`** (`[-1, +1]`) and **`reward_formula_id`** (e.g. `twin_reward_v1`) so downstream learning and QA stay auditable. **Do not re-score** stored events when the formula evolves: new behaviour ships under a new `reward_formula_id` (see `API_CONTRACTS.md` Twin notes).

**Twin settings (`twin_settings` collection):** Per `user_id`: `capture_enabled` (bool). When false, Orchestrator rejects new ingest batches with `status_code: ignored_capture_disabled` (and `ignored: true`) and may still omit procedural injection depending on policy (current: ingest blocked; existing procedural summary can remain until cleared).

**Procedural hints (`procedural_hints` collection):** One document per `user_id` with `summary` (human-readable aggregate), `stats` (event type counts), `updated_at`. Refreshed after successful batch inserts and via **POST /twin/procedural/refresh**.

**Idempotency (`twin_idempotency` collection):** Stores `idempotency_key` per user for batch POSTs so retries do not duplicate inserts.

## Memory Engine interface (for Orchestrator / Learning Engine)

For the demo, the Orchestrator and Learning Engine need a **minimal API** over the stores. This can be implemented as a small service (e.g. FastAPI or .NET) or as shared libraries + direct DB access; for PMV, either is fine. The contract:

| Operation | Input | Output | Store |
|-----------|--------|--------|-------|
| **Get last N turns** | session_id, N | list of { role, content, id } | Episodic (MongoDB) |
| **Append turn** | session_id, user_message, assistant_message, message_id | — | Episodic |
| **Get identity** | — | { name, mission, tone, personality_traits, version } | Identity (SQL) |
| **Store feedback** | session_id, message_id, positive | — | Episodic or separate Feedback collection |
| **Get history (admin)** | session_id or user_id | full messages + feedback | Episodic |
| **List feedback (errors)** | optional filters | list of { session_id, message_id, positive, ... } | Feedback / Learning |
| **POST twin work-events batch** | user_id, events[], optional idempotency_key | { ok, inserted, idempotent? } | Mongo `work_events` (+ procedural refresh) |
| **GET twin settings** | user_id | { user_id, capture_enabled } | Mongo `twin_settings` |
| **PUT twin settings** | user_id, capture_enabled | updated document | Mongo `twin_settings` |
| **GET twin procedural** | user_id | { summary, stats, updated_at } | Mongo `procedural_hints` |
| **List work events (admin)** | user_id, limit | list of work event documents | Mongo `work_events` |

**Demo shortcut:** Orchestrator can talk to MongoDB and PostgreSQL directly (no separate Memory service) if simpler; the important part is that these operations exist and are used consistently. For scale, replace with a dedicated Memory API.

## References

- Backlog: Epic 2 (US2.1–US2.3)
- Module: `memory-engine/`
- Architecture: Memory System in ARCHITECTURE.md
