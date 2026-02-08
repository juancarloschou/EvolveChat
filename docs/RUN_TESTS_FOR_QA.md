# How to run tests for QA (Juan Carlos / JPO)

**Purpose:** Run the basic module tests so the Documentation Agent (QA) can record **pass/fail** and any blockers. Report the output (or a short summary) back to QA. **When IT1.1–IT1.3 pass with the stack up**, JPO uses this to **mark IT1.1–IT1.3 Done** in [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1.

**Reference:** [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §2 — UT scope per module.

---

## 1. Prerequisites

- **Node.js** (frontend)
- **.NET SDK** (api-gateway)
- **Python 3.10+** — use **virtual environments** (venv) per module, not the global Python. See **[LOCAL_SETUP_PYTHON.md](LOCAL_SETUP_PYTHON.md)** for step-by-step: create `.venv`, activate, `pip install -r requirements.txt`, then run tests.

---

## 2. Commands (run from repo root `EvolveChat`)

### Frontend
```powershell
cd frontend
npm test
cd ..
```
**Expected:** Test run (e.g. Vitest); note if **all pass** or list failing tests/errors.

---

### API Gateway
```powershell
cd api-gateway
dotnet test EvolveChat.ApiGateway.sln
cd ..
```
**Expected:** Build + test; **10 tests** (Chat, Feedback, Admin, Memory controllers + Health endpoint). Note **Passed** count or any failure.

---

### Orchestrator (Python) — use venv

```powershell
cd orchestrator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest tests/ -v --tb=short
deactivate
cd ..
```
**Expected:** Pytest output; note **passed/failed** and any error lines. (If `.venv` already exists, just activate and run pytest.)

---

### Memory-engine (Python) — use venv

```powershell
cd memory-engine
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest tests/ -v --tb=short
deactivate
cd ..
```
**Expected:** Pytest output; note **passed/failed** and any error lines.

---

### Learning-engine (Python) — use venv

```powershell
cd learning-engine
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest tests/ -v --tb=short
deactivate
cd ..
```
**Expected:** Pytest output; note **passed/failed** and any error lines.

---

### Optional: Integration tests IT1.x (deployment/tests/)

**Requires:** Stack running. On Windows, **start Docker Desktop** first, then `docker-compose up` in `deployment/`. Without Docker running you get: `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`. Then (use venv):

```powershell
cd deployment/tests
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest it1_chat_and_health.py -v --tb=short
deactivate
cd ../..
```
**Expected:** IT1.1–IT1.3 (chat E2E, memory, health) pass or fail. Only run if you have the stack up (`docker-compose up` in `deployment/`). Pytest does not auto-collect `it1_*.py`; specify the file explicitly.

---

### Optional: Integration tests IT2.x (deployment/tests/)

**Requires:** Stack running (`docker-compose up` in `deployment/`). Same venv as IT1.x.

```powershell
cd deployment/tests
.\.venv\Scripts\Activate.ps1
python -m pytest it2_feedback_prompt_admin_stack.py -v --tb=short
deactivate
cd ../..
```
**Expected:** IT2.1 (feedback E2E), IT2.2 (prompt tuning), IT2.3 (admin history/stats/errors), IT2.4 (full stack smoke) pass or fail. When the run **passes**, JPO can mark IT2.1–IT2.4 Done in IMPLEMENTER_ASSIGNMENTS §1.

---

### Run integration tests so all 9 pass (IT1.x + IT2.x) — do this yourself

Chat tests need **Ollama on the host** and the **stack** running. Run in order (PowerShell).

**If `ollama` is not recognized** (PowerShell: "The term 'ollama' is not recognized..."), Ollama is not installed on your PC. Install it first: download **Ollama for Windows** from [ollama.com/download](https://ollama.com/download) (run `OllamaSetup.exe`), then close and reopen PowerShell and continue with Step 1.

**Step 1 — Start Ollama on the host**  
In one terminal:
```powershell
ollama serve
```
If you see **"bind: Only one usage of each socket address... is normally permitted"**, Ollama is **already running** (port 11434 in use). Skip `ollama serve` and go to the next command.

In another (or after serve is running):
```powershell
ollama pull llama3.2
```

**Step 2 — Check Ollama**
```powershell
Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -UseBasicParsing
```
Expect status 200 and JSON. If it fails, Ollama is not running.

**Step 3 — Stack up**
```powershell
cd C:\Development\IA\EvolveChat\deployment
docker-compose up -d --build
```

**Step 4 — Run tests**
```powershell
cd C:\Development\IA\EvolveChat\deployment\tests
.\.venv\Scripts\Activate.ps1
python -m pytest it1_chat_and_health.py it2_feedback_prompt_admin_stack.py -v --tb=short
```
If **9 passed**, report to JPO to mark IT1.1–IT1.3 and IT2.1–IT2.4 Done in §1.

---

## 3. What to report back to QA (and instructions for QA / whoever has stack)

**Instructions for QA / whoever has the stack (same as in IMPLEMENTER_ASSIGNMENTS.md §2 — Implementer report):**

1. **Ejecutar** `docker-compose up` en `deployment/`.
2. En `deployment/tests/`: ejecutar `pytest it1_chat_and_health.py -v`.
3. **Reportar** pass/fail al JPO/QA.
4. Si IT1.x **pasan**, el JPO marcará IT1.1–IT1.3 Done en IMPLEMENTER_ASSIGNMENTS §1.
5. **Opcional:** `pytest it2_feedback_prompt_admin_stack.py -v` para verificar IT2.1–IT2.4 con el mismo stack.

---

**Template to send to QA / JPO:**
Copy or summarize something like this and send it to the Documentation Agent (QA):

```
**Tests run on:** 2025-02-06

| Module           | Result   | Notes |
|------------------|----------|-------|
| frontend         | Pass     | 3 passed (Vitest, `src/api.test.ts`). |
| api-gateway      | Pass     | 10 passed (xUnit, `EvolveChat.ApiGateway.sln`). |
| orchestrator     | Pass     | 14 passed, 1 warning (Pydantic `config` deprecation in main.py:67). |
| memory-engine    | Pass     | 6 passed. |
| learning-engine  | Pass     | 3 passed. |
| deployment/tests (IT1.x) | Pass/Partial/Fail | e.g. "3 passed" or "1 passed, 2 failed (502 orchestrator)". |
| deployment/tests (IT2.x) | Pass/Partial/Fail | e.g. "6 passed" or "3 passed, 3 failed". |

**Blockers (if any):** e.g. "Gateway cannot reach orchestrator (502) — check ORCHESTRATOR_URL in deployment."
```

QA will update the status report and, if all pass, can note it in PROJECT_STATUS_REPORT / DOCUMENTATION_AGENT_SELF_REVIEW. If IT1.x pass with the stack up, JPO can mark IT1.1–IT1.3 Done in IMPLEMENTER_ASSIGNMENTS §1.

**Implementer → JPO / QA (2026-02-06):** IT2.1–IT2.4 test code is in place; no dependency on IT1.x. **QA / quien tenga stack:** run `docker-compose up` in deployment/, then in deployment/tests/: `pytest it1_chat_and_health.py -v` and report pass/fail; if pass, JPO marks IT1.1–IT1.3 Done in §1. Optionally run `pytest it2_feedback_prompt_admin_stack.py -v` to verify IT2.1–IT2.4 with stack. See IMPLEMENTER_ASSIGNMENTS §2 for the same instructions.

---

## 4. Last test run results (QA)

**Single source of truth:** Latest QA validation run (results, date, command, note for JPO) is in **[QA_AND_TEST_PLAN.md §9.1](QA_AND_TEST_PLAN.md#91-latest-qa-validation-run-for-jpo)**. Update that section when you run the integration tests; this file only points to it.

---

**Previous run (2026-02-07, before Ollama + timeout fix):** Modules passed; IT1.x and IT2.x partial (502 / timeout). Blocker resolved: Ollama on host + chat timeout 120 s in deployment/tests.

| Module           | Result   | Notes |
|------------------|----------|-------|
| frontend         | **Pass** | 3 passed (Vitest, `src/api.test.ts`). |
| api-gateway      | **Pass** | 10 passed (xUnit, `EvolveChat.ApiGateway.sln`). |
| orchestrator     | **Pass** | 14 passed, 1 warning (Pydantic `config` deprecation). |
| memory-engine    | **Pass** | 6 passed. |
| learning-engine  | **Pass** | 3 passed. |
| deployment/tests (IT1.x) | **Partial** (then **Pass** after fix) | Previously: 1 passed, 2 failed (timeout/502). After 120 s timeout + Ollama: **3 passed**. |
| deployment/tests (IT2.x) | **Partial** (then **Pass** after fix) | Previously: 3 passed, 3 failed. After fix: **6 passed**. |

**Blocker for IT1.1–IT1.2 and IT2.1/IT2.4:** Resolved (ARQ 2026-02-07): gateway→orchestrator URL fixed; gateway now reaches orchestrator. Previous blocker (connection refused localhost:8000) is fixed. Ensure the orchestrator container is running and the gateway’s orchestrator URL in the deployment environment points at the **orchestrator service** (e.g. `http://orchestrator:8000` inside Docker), See "ARQ fix applied" and "Remaining blocker" below.  
**ARQ fix applied (2026-02-07):** Gateway was not reading the Docker env for the orchestrator URL. In **deployment/docker-compose.yml**, api-gateway env was changed from `ORCHESTRATOR_URL` to **`Orchestrator__BaseUrl: http://orchestrator:8000`** so .NET Configuration picks it up (Section__Key format). No code change in api-gateway. After `docker-compose down` and `docker-compose up --build -d`, gateway correctly calls the orchestrator service. The previous "Connection refused (localhost:8000)" is **resolved**.

**Remaining blocker for full IT pass:** The 502 is now returned by the **orchestrator** (gateway gets "Orchestrator unavailable: Response status code does not indicate success: 502 (Bad Gateway)"). So the failure is in the chain **orchestrator → llm-runtime → Ollama**. **Ollama must be running on the host** (`ollama serve` and e.g. `ollama pull llama3.2`) so that llm-runtime (which uses `host.docker.internal:11434`) can reach it. When Ollama is running, re-run `pytest it1_chat_and_health.py -v` and `pytest it2_feedback_prompt_admin_stack.py -v` in `deployment/tests/`; if all pass, JPO can mark IT1.1–IT1.3 and IT2.1–IT2.4 Done.

**Read timeout on chat (IT1.1, IT1.2):** If tests fail with `ReadTimeoutError` on `localhost:8080` (e.g. timeout=30), the first LLM inference (Ollama cold start) can take 60–120 seconds. The chat integration tests use a **120s timeout** for POST /chat so cold start is covered. If you still see timeouts, ensure Ollama has the model loaded (e.g. run one chat from the UI or `ollama run llama3.2` once) before running pytest.

**JPO:** Architecture blocker (gateway → orchestrator URL) is **resolved**. IT1.1–IT1.3 and IT2.x can be marked Done once Ollama is running on the host and the integration tests pass.

---

**Instructions for ARQ (to resolve remaining 502 — orchestrator → LLM chain):**

1. **Confirm the failing chain:** Gateway → Orchestrator (✅) → **llm-runtime** → **Ollama (host)**. The 502 is returned by the orchestrator when it calls `LLM_BASE_URL` (llm-runtime at `http://llm-runtime:8080`). So either llm-runtime is returning 502 to the orchestrator, or llm-runtime cannot reach Ollama.
2. **Ollama on host (required for chat):**  
   - On the **host** (not in Docker): run `ollama serve` and `ollama pull llama3.2` (or the model in `OLLAMA_MODEL`, default `llama3.2`).  
   - llm-runtime uses `OLLAMA_BASE_URL: http://host.docker.internal:11434` (see `deployment/docker-compose.yml`). On Windows/Mac `host.docker.internal` resolves to the host; on Linux, `extra_hosts: host.docker.internal:host-gateway` is set.  
   - Verify from the host: `curl http://localhost:11434/api/tags` (or open in browser). If Ollama is not running, the ITs that need chat will keep failing with 502.
3. **If Ollama is already running:**  
   - Check **orchestrator → llm-runtime**: from inside the orchestrator container, `curl http://llm-runtime:8080/health`. llm-runtime exposes `GET /health` (returns `{"status":"healthy","ollama":"ok"}` when it can reach Ollama).  
   - Check **llm-runtime → Ollama**: from inside the llm-runtime container, `curl http://host.docker.internal:11434/api/tags`. If this fails, fix networking (firewall, Docker network, or use host network where appropriate).  
   - Check orchestrator logs and llm-runtime logs when a chat request is sent: `docker compose -f deployment/docker-compose.yml logs orchestrator llm-runtime --tail=50` (adjust path). The exact 502 source (orchestrator proxy vs llm-runtime response) will appear there.
4. **Documentation:** Ensure [deployment/README.md](deployment/README.md) or [GETTING_STARTED](GETTING_STARTED.md) states: "For integration tests that call chat, start Ollama on the host: `ollama serve`, `ollama pull <model>`; then run the stack and pytest in deployment/tests/."

**Implementer (2026-02-07):**
- **api-gateway:** Added solution `EvolveChat.ApiGateway.sln`, test project `EvolveChat.ApiGateway.Tests` (xUnit, Moq, WebApplicationFactory). Tests: ChatController (2), FeedbackController (2), AdminController (3), MemoryController (2), HealthEndpoint (1). Main project: excluded Test folder from compile; added Swashbuckle.AspNetCore; added `public partial class Program` for test host; InternalsVisibleTo for tests.
- **frontend:** Added `src/api.test.ts` (Vitest) — getApiBase, postChat, postFeedback (mocked fetch). F1.1, F1.2, F2.1 traceability.

**Fixes applied previously (QA):**
- **memory-engine:** `requirements.txt` — added `httpx>=0.26.0`.
- **learning-engine:** `requirements.txt` — added `pytest>=7.4.0`.
- **deployment/tests:** Use `pytest it1_chat_and_health.py` or `pytest it2_feedback_prompt_admin_stack.py` when stack is up.
