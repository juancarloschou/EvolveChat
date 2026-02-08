# Orchestrator — Development Instructions

- **Language:** Python; code and comments in English.
- **Prompt:** Never put user content unsanitised into system prompt; escape or truncate if needed.
- **Memory:** Respect user/session boundaries; do not leak data across users.
- **LLM:** Handle timeouts and errors; return a safe fallback message to API Gateway.
- **Feedback:** Persist to Learning Engine (or Memory) with minimal PII; include session_id and message reference for training.
