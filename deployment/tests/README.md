# EvolveChat — Integration tests (IT1.x, IT2.x, IT7.x)

## Comando para ejecutar todos los tests (IT1.1–IT1.3, IT2.1–IT2.4, IT7.1–IT7.11)

1. **Levantar el stack:** en una terminal, desde la raíz del repo:
   ```bash
   cd deployment && docker-compose up --build
   ```
2. **En otra terminal**, instalar dependencias y ejecutar los tests:
   ```bash
   cd deployment/tests && pip install -r requirements.txt && python -m pytest -v
   ```
   Solo IT1.x:
   ```bash
   cd deployment/tests && pip install -r requirements.txt && python -m pytest it1_chat_and_health.py -v
   ```
   Solo IT2.x:
   ```bash
   cd deployment/tests && pip install -r requirements.txt && python -m pytest it2_feedback_prompt_admin_stack.py -v
   ```
   Solo IT7.x (Twin IA v2):
   ```bash
   cd deployment/tests && pip install -r requirements.txt && python -m pytest it7_twin_v2.py -v
   ```
   Same suite via script entrypoint: `python it7_twin_v2.py` (from `deployment/tests/`) or `python deployment/tests/it7_twin_v2.py` (from repo root)—both invoke **pytest** on this file. Running the `.py` file used to print nothing because pytest was not started; the file now calls `pytest.main([...])` in `__main__`.

**Nota:** Cuando los tests pasen, el **JPO** marca IT1.1, IT1.2, IT1.3 y/o IT2.1–IT2.4 como ✅ Done en [IMPLEMENTER_ASSIGNMENTS.md](../../docs/IMPLEMENTER_ASSIGNMENTS.md) §1.

**Tests IT2.x:** IT2.1 (feedback E2E persist + retrievable), IT2.2 (prompt tuning: regla en Learning Engine + chat), IT2.3 (admin: history, stats, errors), IT2.4 (stack completo: health + chat + feedback + admin). Ver [BACKLOG_DEMO_2_WEEKS.md](../../docs/BACKLOG_DEMO_2_WEEKS.md) §4.1.

**Tests IT7.x (Twin IA core):** IT7.1 accepted ingest, IT7.2 capture-disabled branch, IT7.3 unauthorized branch (optional/env-gated), IT7.4 idempotent ingest, IT7.5 procedural chat path, IT7.6 graceful chat with capture disabled, IT7.7 allowlist enforcement, IT7.8 capture OFF hard block, IT7.9 evidence threshold vs procedural lines (`GET {MEMORY_ENGINE}/twin/procedural`), IT7.10 procedural visibility smoke, IT7.11 graceful fallback UX. Ver [QA_AND_TEST_PLAN.md](../../docs/QA_AND_TEST_PLAN.md) §12.4 and §13.

---

**Environment:**

| Variable | Default | Description |
|----------|---------|-------------|
| `GATEWAY_URL` | `http://localhost:8080` | API Gateway base URL (tests call /v1/chat, /v1/feedback, /v1/memory/history, /v1/admin/stats, /v1/admin/errors). |
| `MEMORY_ENGINE_URL` | `http://localhost:5001` | **IT7.9 only:** direct `GET /twin/procedural` (default host port; override if Memory is mapped elsewhere). |
| `LEARNING_ENGINE_URL` | `http://localhost:5002` | Learning Engine base URL (solo IT2.2: POST/GET /rules). |
| `TWIN_REQUIRE_AUTH_TEST` | `0` | Set `1` to enforce IT7.3 unauthorized branch (when orchestrator requires `X-Twin-Api-Key`). |
| `IT7_SKIP_STACK_GATE` | `1` | When `1`, IT7 collection probes `GET /v1/admin/twin-settings` with **retries** (see below). If Memory never becomes reachable, all IT7 tests are **skipped** with one explanation. Set `0` to always run IT7 and see per-test failures. |
| `IT7_STACK_GATE_ATTEMPTS` | `15` | Number of probe attempts (default ~30s total wait with delay 2). |
| `IT7_STACK_GATE_DELAY_SEC` | `2` | Seconds to sleep between failed probes. |

**All IT7 tests show SKIPPED:** the stack gate still sees failure on `GET /v1/admin/twin-settings` after all retries (Memory not ready, wrong `GATEWAY_URL`, or Gateway cannot reach memory-engine). **`GET /health` on the Gateway is not a substitute** — it does not call Memory. Run **`pytest -rs`** to print each skip reason, or temporarily **`IT7_SKIP_STACK_GATE=0`** to see raw assertion errors.

**Why IT7 can fail with 502 while `GET /health` is 200:** The gateway health route does not call Memory Engine. Twin and admin twin routes **do**. If Memory is down or the gateway points to the wrong URL (e.g. host `dotnet run` with default `localhost:5001` and no engine on that port), you get `{"detail":"Memory Engine unavailable"}`. Run **`docker-compose up --build`** from `deployment/` so `memory-engine` is up and `MemoryEngine__BaseUrl` matches (in Compose: `http://memory-engine:5001` inside Docker; from the host you can hit memory on `http://localhost:5001`).

```bash
GATEWAY_URL=http://localhost:8080 python -m pytest -v
LEARNING_ENGINE_URL=http://localhost:5002 python -m pytest it2_feedback_prompt_admin_stack.py -v
TWIN_REQUIRE_AUTH_TEST=1 GATEWAY_URL=http://localhost:8080 python -m pytest it7_twin_v2.py -v
```

**Traceability:** Tests are aligned with [BACKLOG_DEMO_2_WEEKS.md](../../docs/BACKLOG_DEMO_2_WEEKS.md) §4.1/§3.11 and [QA_AND_TEST_PLAN.md](../../docs/QA_AND_TEST_PLAN.md). Each test file references task IDs (IT1.1–IT1.3, IT2.1–IT2.4, IT7.1–IT7.11).
