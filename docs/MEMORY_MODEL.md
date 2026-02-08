# Memory Model

Supporting document for Epic 2 and the Memory Engine.

## Types of memory

| Type | Purpose | Storage |
|------|---------|---------|
| **Episodic** | Per-user conversation history, turns, context | MongoDB |
| **Semantic** | Extracted knowledge, facts, general beliefs | SQL (e.g. PostgreSQL) |
| **Vector** | Embeddings for similarity search (RAG, retrieval) | Qdrant / FAISS |
| **Identity** | Bot identity: mission, tone, personality, values | SQL |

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

**Demo shortcut:** Orchestrator can talk to MongoDB and PostgreSQL directly (no separate Memory service) if simpler; the important part is that these operations exist and are used consistently. For scale, replace with a dedicated Memory API.

## References

- Backlog: Epic 2 (US2.1–US2.3)
- Module: `memory-engine/`
- Architecture: Memory System in ARCHITECTURE.md
