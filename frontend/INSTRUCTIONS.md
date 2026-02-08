# Frontend — Development Instructions

- **Language:** TypeScript preferred; code and comments in English.
- **API:** Use base URL from env (e.g. `VITE_API_URL`); see [docs/API_CONTRACTS.md](../docs/API_CONTRACTS.md).
- **Auth:** Send JWT in `Authorization: Bearer <token>`; handle 401 (e.g. redirect to login).
- **Feedback:** On 👍/👎 call `POST /feedback` with session_id, message_id, and positive flag.
- **Errors:** Show user-friendly messages; log to console or monitoring in dev.
- **Accessibility:** Use semantic HTML and ARIA where needed for chat and buttons.
