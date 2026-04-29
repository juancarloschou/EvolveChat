# Memory Engine — EvolveChat

Stores and retrieves episodic (conversations), semantic (knowledge), vector (embeddings), and identity data.

## Role

- **Episodic:** Store and query conversation history per user/session (MongoDB).
- **Semantic:** Store beliefs, propositions, confidence (SQL).
- **Vector:** Store and search embeddings for RAG (Qdrant/FAISS).
- **Identity:** Store bot identity: mission, tone, personality (SQL).

Orchestrator and Learning Engine call this layer (via API or direct DB depending on design).

## Stack

- **MongoDB** — episodic (conversations)
- **SQL Server or PostgreSQL** — semantic, identity
- **Qdrant or FAISS** — vector store
- **Implementation:** Can be a separate service (e.g. .NET or Python API) or direct DB access from Orchestrator/Learning Engine

## Structure (to be created)

```
memory-engine/
├── episodic/      # MongoDB schemas, repos, or API
├── semantic/      # SQL schema, migrations, repos
├── vector/        # Indexing and search (Qdrant/FAISS client)
├── identity/      # Identity CRUD and versioning
└── README.md (this file)
```

## Backlog

- **Epic 2:** US2.1 (conversations), US2.2 (vector), US2.3 (identity)
- **Epic 1:** US1.2 (history)
- **Epic 4:** US4.1 (identity table)

## Config

- **MONGODB_URI**, **MONGODB_DB_NAME** — Episodic store (conversations, feedback).
- **IDENTITY_DB_URI** — PostgreSQL connection for identity table (e.g. `postgresql://postgres:postgres@host:5432/godmarketing`). Default: `postgresql://postgres:postgres@localhost:5432/godmarketing`.

## Endpoints (Memory Engine API)

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check (MongoDB ping). |
| GET | /sessions/{session_id}/turns | Last N turns for session (episodic). |
| POST | /sessions/{session_id}/turns | Append one turn (user + assistant). |
| GET | /admin/stats | Usage and feedback counts. |
| GET | /admin/sessions | List recent sessions. |
| GET | /admin/errors | List negative feedback (G2.3, US5.2). |
| POST | /feedback | Store 👍/👎 feedback. |
| GET | **/identity** | **Current bot identity** (name, mission, tone, personality_traits, evolution_version). **M1.2** — used by orchestrator for system prompt. |

## Docs

- [Memory model](../docs/MEMORY_MODEL.md)
- [Identity, values, emotions](../docs/IDENTITY_VALUES_EMOTIONS.md)
- [Architecture](../docs/ARCHITECTURE.md)

## Local development and tests

From `memory-engine/`:

```bash
pip install -r requirements.txt
PYTHONPATH=. pytest -q
```

The service uses **Motor** (async MongoDB). If `pytest` fails with `ModuleNotFoundError: motor`, install dependencies from `requirements.txt` in the same environment you use to run tests (venv or global Python).
