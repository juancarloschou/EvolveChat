# EvolveChat — Integration tests (IT1.x, IT2.x)

## Comando para ejecutar todos los tests (IT1.1–IT1.3, IT2.1–IT2.4)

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

**Nota:** Cuando los tests pasen, el **JPO** marca IT1.1, IT1.2, IT1.3 y/o IT2.1–IT2.4 como ✅ Done en [IMPLEMENTER_ASSIGNMENTS.md](../../docs/IMPLEMENTER_ASSIGNMENTS.md) §1.

**Tests IT2.x:** IT2.1 (feedback E2E persist + retrievable), IT2.2 (prompt tuning: regla en Learning Engine + chat), IT2.3 (admin: history, stats, errors), IT2.4 (stack completo: health + chat + feedback + admin). Ver [BACKLOG_DEMO_2_WEEKS.md](../../docs/BACKLOG_DEMO_2_WEEKS.md) §4.1.

---

**Environment:**

| Variable | Default | Description |
|----------|---------|-------------|
| `GATEWAY_URL` | `http://localhost:8080` | API Gateway base URL (tests call /v1/chat, /v1/feedback, /v1/memory/history, /v1/admin/stats, /v1/admin/errors). |
| `LEARNING_ENGINE_URL` | `http://localhost:5002` | Learning Engine base URL (solo IT2.2: POST/GET /rules). |

```bash
GATEWAY_URL=http://localhost:8080 python -m pytest -v
LEARNING_ENGINE_URL=http://localhost:5002 python -m pytest it2_feedback_prompt_admin_stack.py -v
```

**Traceability:** Tests are aligned with [BACKLOG_DEMO_2_WEEKS.md](../../docs/BACKLOG_DEMO_2_WEEKS.md) §4.1 and [QA_AND_TEST_PLAN.md](../../docs/QA_AND_TEST_PLAN.md). Each test file references the task ID (IT1.1–IT1.3, IT2.1–IT2.4).
