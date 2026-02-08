# EvolveChat — Pragmatic Demo Path (with Cursor Agents)

This is the **single entry point** for advancing the project toward the 2-week demo. It gives a clear order of work and **copy-paste prompts** you can give to Cursor to implement each step.

---

## How to use this with Cursor

1. **Start at Phase 1** and do steps in order. Each phase ends with something testable.
2. **Copy the "Cursor prompt"** for a step and paste it into Cursor (or refine it). The agent should read `docs/AGENT_TASKS.md`, `docs/API_CONTRACTS.md`, and the relevant module README.
3. **After each step**, run the affected module (e.g. `dotnet run`, `uvicorn main:app`, `npm run dev`) and test as described.
4. **If a step touches several modules**, you can split it: e.g. "Implement only the Orchestrator part of step 1.2" then "Implement the API Gateway part."

---

## Phase 0 — Prerequisites (before coding)

- **Ollama** installed and running. Pull a model: `ollama pull mistral` or `ollama pull llama3.1`. Confirm: `curl http://localhost:11434/api/generate -d '{"model":"mistral","prompt":"Hi","stream":false}'`.
- **MongoDB** and **PostgreSQL** running (local or Docker). From repo root: `cd deployment && docker-compose up -d mongodb postgres`.
- **Env:** Copy `deployment/env.example` to `deployment/.env` (or set vars in each app). At minimum: `LLM_BASE_URL=http://localhost:11434` (Ollama), MongoDB and Postgres connection strings.

**Cursor prompt (optional):**  
*"Review docs/GETTING_STARTED.md and deployment/env.example. List the exact environment variables and commands needed to run MongoDB, Postgres, and Ollama for the EvolveChat demo. Update GETTING_STARTED if anything is missing."*

---

## Phase 1 — Demo spine (user sends message → gets reply)

Goal: End-to-end chat with no memory and no auth. User types in browser, sees one reply from the model.

### Step 1.1 — Orchestrator: POST /chat calling Ollama

- **Task:** In `orchestrator/`, add a FastAPI app with `POST /chat`. Body: `{ "message": "...", "session_id": "..." }`. Call Ollama at `LLM_BASE_URL` (e.g. `http://localhost:11434/api/generate`). Build a minimal system prompt (e.g. "You are a helpful assistant.") + user message. Return `{ "response": "...", "session_id": "...", "message_id": "..." }`. Use config for `LLM_BASE_URL`. See `docs/API_CONTRACTS.md` for the exact schema.
- **Test:** `curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message":"Hello","session_id":"test-1"}'` → JSON with `response`.

**Cursor prompt:**  
*"Implement step 1.1 in docs/DEMO_PATH.md: add a FastAPI app in orchestrator/ with POST /chat that calls Ollama at LLM_BASE_URL and returns response, session_id, and message_id. Follow docs/API_CONTRACTS.md and orchestrator/INSTRUCTIONS.md. Add requirements.txt and a minimal config (env) for LLM_BASE_URL."*

### Step 1.2 — API Gateway: POST /chat and GET /health

- **Task:** In `api-gateway/`, add a `ChatController` with `POST /chat` that forwards the body to the Orchestrator and returns the Orchestrator response. Add `GET /health` that returns 200 (and optionally pings Orchestrator). Use `IHttpClientFactory` and config for Orchestrator URL. No auth for demo.
- **Test:** Run Orchestrator on 8000, Gateway on 5000. `curl -X POST http://localhost:5000/chat ...` → same as calling Orchestrator directly.

**Cursor prompt:**  
*"Implement step 1.2 in docs/DEMO_PATH.md: add ASP.NET Core API Gateway with POST /chat (forward to Orchestrator) and GET /health. Use appsettings or env for Orchestrator URL. Follow docs/API_CONTRACTS.md and api-gateway/INSTRUCTIONS.md."*

### Step 1.3 — Frontend: chat UI

- **Task:** In `frontend/`, create a React app (e.g. Vite + TypeScript). One page: message list, text input, Send button. On Send: POST to API Gateway `/chat` with `{ message, session_id }`. Generate session_id once (e.g. uuid) and keep it in state. Display assistant reply in the list. Use env for API base URL (e.g. VITE_API_URL).
- **Test:** Open app in browser; type "Hello"; see assistant reply. **First E2E done.**

**Cursor prompt:**  
*"Implement step 1.3 in docs/DEMO_PATH.md: add a React (Vite + TS) chat UI in frontend/ that calls POST /chat on the API Gateway, keeps session_id in state, and displays user and assistant messages. Use docs/API_CONTRACTS.md and frontend/INSTRUCTIONS.md. Add .env.example with VITE_API_URL."*

---

## Phase 2 — Memory (conversation history + identity)

Goal: Bot remembers the last N turns and uses a stored identity in the prompt.

### Step 2.1 — Memory: episodic store + identity table

- **Task:** In `memory-engine/` (or directly in Orchestrator if you prefer no separate service): (1) MongoDB: collection for conversations; document per session with `session_id`, `messages[]` (each: role, content, id), `updated_at`. (2) PostgreSQL: table `identity` with columns name, mission, tone, personality_traits (JSON or text), evolution_version. Insert one row for EvolveChat. Expose or use from Orchestrator: get_last_turns(session_id, N), append_turn(session_id, user_msg, assistant_msg, message_id), get_identity().
- **Test:** Append a turn via script or Orchestrator; read it back. Read identity row.

**Cursor prompt:**  
*"Implement step 2.1 in docs/DEMO_PATH.md: add episodic conversation storage in MongoDB (session_id, messages array with role, content, id) and identity table in PostgreSQL (name, mission, tone, personality_traits, evolution_version). Provide functions or API: get_last_turns(session_id, N), append_turn(...), get_identity(). See docs/MEMORY_MODEL.md and memory-engine/README.md. Seed one identity row for EvolveChat."*

### Step 2.2 — Orchestrator: use memory in /chat

- **Task:** In Orchestrator POST /chat: (1) Load identity (get_identity) and put it in the system prompt. (2) Get last N turns for session_id (e.g. 10). (3) Build prompt: system + identity + last turns + new user message. (4) Call Ollama. (5) Append the new turn (user message, assistant response, message_id) to the episodic store. Return response and message_id as before.
- **Test:** Send 2–3 messages in the same session; verify context (e.g. ask "What did I say first?"). **E2E with memory.**

**Cursor prompt:**  
*"Implement step 2.2 in docs/DEMO_PATH.md: in orchestrator POST /chat, load identity and last N turns from memory, build prompt (system + identity + history + user message), call Ollama, append turn to episodic store, return response. Follow docs/MEMORY_MODEL.md and orchestrator/INSTRUCTIONS.md."*

---

## Phase 3 — Feedback (👍/👎)

Goal: User can send feedback per message; it is stored for learning.

### Step 3.1 — Feedback end-to-end

- **Task:** (1) Frontend: add 👍/👎 per assistant message; on click call POST /feedback with session_id, message_id, positive. (2) API Gateway: add POST /feedback, forward to Orchestrator. (3) Orchestrator: add POST /feedback; persist to MongoDB (e.g. feedback collection: session_id, message_id, positive, timestamp).
- **Test:** Send a message, click 👎; check DB or a simple GET that feedback was stored.

**Cursor prompt:**  
*"Implement step 3.1 in docs/DEMO_PATH.md: frontend 👍/👎 per message calling POST /feedback; API Gateway and Orchestrator POST /feedback that stores session_id, message_id, positive in MongoDB. Use docs/API_CONTRACTS.md. This is US3.1 in docs/AGENT_TASKS.md."*

---

## Phase 4 — Identity and values in prompt

Goal: Responses align with EvolveChat identity and fixed values.

### Step 4.1 — Values and filters in Orchestrator

- **Task:** In the system prompt built in Orchestrator, add the fixed values from `docs/IDENTITY_VALUES_EMOTIONS.md` (do not harm, do not manipulate, etc.). Optionally add a simple post-check: if the model output contains clearly harmful phrases, replace with a short safe message. No ML; just string rules for demo.
- **Test:** Ask something borderline; reply should stay within values (or be replaced).

**Cursor prompt:**  
*"Implement step 4.1 in docs/DEMO_PATH.md: add fixed value rules from docs/IDENTITY_VALUES_EMOTIONS.md to the Orchestrator system prompt. Optionally add a lightweight post-filter for obviously harmful output. See orchestrator/INSTRUCTIONS.md."*

---

## Phase 5 — Learning (prompt tuning first)

Goal: Negative feedback produces a prompt rule that is injected on the next request.

### Step 5.1 — Prompt tuning (minimal)

- **Task:** (1) Store "prompt rules" somewhere (e.g. MongoDB collection or JSON file): list of strings like "Avoid X", "Prefer Y". (2) When feedback is negative, append a simple rule derived from the message (e.g. "User disliked: [topic or keyword]") or a generic "Be more careful with this type of question." (3) In Orchestrator, when building the system prompt, append these rules. Learning Engine can be a simple script or an endpoint that the Orchestrator calls to get current rules.
- **Test:** Send message, give 👎, add a rule (manually or via a minimal admin). Send another message; rule should appear in prompt (e.g. check logs or ask model to repeat the rule).

**Cursor prompt:**  
*"Implement step 5.1 in docs/DEMO_PATH.md: store prompt rules (e.g. in MongoDB or file); when feedback is negative, add a simple rule. Orchestrator loads current rules and appends them to the system prompt. See docs/LEARNING_AND_LORA.md and US3.4 in docs/AGENT_TASKS.md."*

---

## Phase 6 — Admin and deployment

Goal: Admin can see history and stats; full stack runs with Docker.

### Step 6.1 — Admin: history and stats

- **Task:** (1) API Gateway: GET /memory/history?session_id=... (and optionally GET /admin/stats: total conversations, message count, feedback counts). (2) Frontend: simple admin page with list of sessions or one session history, and a stats panel (conversations, messages, 👍/👎 counts). Auth can be a single API key header for demo.
- **Test:** Open admin page; see at least one conversation and basic numbers.

**Cursor prompt:**  
*"Implement step 6.1 in docs/DEMO_PATH.md: add GET /memory/history and GET /admin/stats to API Gateway (forward to Orchestrator or Memory); add a simple admin page in frontend showing history and stats. See US1.3, US5.1, US5.2 in docs/AGENT_TASKS.md and docs/API_CONTRACTS.md."*

### Step 6.2 — Docker and Compose

- **Task:** Add Dockerfile to frontend, api-gateway, orchestrator. Update deployment/docker-compose.yml to build and run these services + MongoDB + Postgres. Document in deployment/README how to run `docker-compose up --build` and open the frontend. LLM: for demo, run Ollama on the host and point Orchestrator to host URL (e.g. host.docker.internal:11434) or add Ollama to Compose if you have GPU support.
- **Test:** `docker-compose up --build`; open frontend URL; chat works.

**Cursor prompt:**  
*"Implement step 6.2 in docs/DEMO_PATH.md: add Dockerfiles for frontend, api-gateway, orchestrator. Update deployment/docker-compose.yml to run them with MongoDB and Postgres. Document in deployment/README. LLM: use host.docker.internal for Ollama or document GPU setup. See Epic 6 in docs/AGENT_TASKS.md."*

---

## What to do after the demo path

- **LoRA (optional):** Follow US3.2 and US3.3 in `docs/AGENT_TASKS.md`: generate training examples from negative feedback, run one LoRA training, load adapter in Ollama or custom runtime.
- **Vector DB:** Add Qdrant/FAISS and RAG in Orchestrator (US2.2).
- **Auth:** Replace no-auth/API-key with JWT and user identity.
- **CI/CD:** Add GitHub Actions (or Azure DevOps) as in `deployment/CI-CD.md`.

---

## Summary: order of Cursor prompts

1. Phase 0 (optional): Prerequisites and GETTING_STARTED.
2. **1.1** Orchestrator POST /chat + Ollama.
3. **1.2** API Gateway POST /chat + GET /health.
4. **1.3** Frontend chat UI → **first E2E**.
5. **2.1** Memory: episodic + identity.
6. **2.2** Orchestrator uses memory in /chat → **E2E with memory**.
7. **3.1** Feedback 👍/👎 end-to-end.
8. **4.1** Values in prompt + light filter.
9. **5.1** Prompt tuning (rules from feedback).
10. **6.1** Admin history + stats.
11. **6.2** Docker + Compose → **demo in one command**.

Use this order so each step builds on the previous one and you can demo incrementally.
