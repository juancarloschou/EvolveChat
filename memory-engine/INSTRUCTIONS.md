# Memory Engine — Development Instructions

- **Language:** Match module implementation (e.g. C# or Python); code and comments in English.
- **Tests:** From `memory-engine/`, run `pip install -r requirements.txt` then `PYTHONPATH=. pytest` (Motor and other deps are listed in `requirements.txt`).
- **Data isolation:** Always filter by user_id/session_id; never return another user's data.
- **Identity:** Version identity rows; Orchestrator reads current version; avoid in-place overwrites without audit.
- **Vector:** Use same embedding model as elsewhere (e.g. LLM embedding or dedicated); normalise before indexing.
- **Migrations:** Version SQL and optional MongoDB schema changes; document in repo.
