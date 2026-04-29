# Twin IA v2 — Productization gates (T7R.1–T7R.5)

**Source of truth for scope:** [FUNCIONAL_TWIN_IA_CORE.md](FUNCIONAL_TWIN_IA_CORE.md).  
**Related backlog:** [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) §3.9b.  
**Demo copy:** [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) §7.

Use this page as a **checklist** when executing the gates after **T7V2.1–T7V2.4** and optional **LM3.1–LM3.3**.

---

## T7R.1 — Scope lock (JPO + Documentation Agent)

| # | Activity | Evidence / artifact |
|---|----------|---------------------|
| 1 | Confirm **in-scope** features for the current window from FUNCIONAL_TWIN_IA_CORE (batches A–C). | Bullet list in JPO sign-off or PROJECT_STATUS_REPORT. |
| 2 | List **explicitly out-of-scope** items (no AGI claims, no unbounded autonomy objectives). | Same doc; no contradictory marketing copy. |
| 3 | Align naming with [NAMING_AND_BRANDING.md](NAMING_AND_BRANDING.md) (EvolveChat; operator-local twin language). | Spot-check Admin + docs. |

**Sign-off:** JPO name / date: _______________

---

## T7R.2 — Contract lock (ingest outcomes)

| # | Activity | Evidence / artifact |
|---|----------|---------------------|
| 1 | `POST /v1/twin/events` taxonomy matches [API_CONTRACTS.md](API_CONTRACTS.md): `accepted`, `ignored_capture_disabled`, `unauthorized` (401 body), plus `idempotent` when applicable. | Doc + sample JSON in runbook. |
| 2 | Orchestrator unit tests cover accepted / ignored_capture_disabled / unauthorized / idempotent paths. | `pytest` in `orchestrator/` with `PYTHONPATH=.` |
| 3 | API Gateway forwards headers (`X-Twin-Api-Key`, `Idempotency-Key`) without altering JSON bodies. | `dotnet test` on gateway tests. |

**Sign-off:** Implementer + QA note / date: _______________

---

## T7R.3 — Idempotent ingest hardening

| # | Activity | Evidence / artifact |
|---|----------|---------------------|
| 1 | Replay same batch with same idempotency key: no duplicate stored events. | `deployment/tests/it7_twin_v2.py` **IT7.4** (with stack). |
| 2 | Document test command in [deployment/tests/README.md](../deployment/tests/README.md). | Copy-paste command + env vars. |

**Sign-off:** QA run id / date: _______________

---

## T7R.4 — Procedural hints and graceful fallback

| # | Activity | Evidence / artifact |
|---|----------|---------------------|
| 1 | Procedural block title matches orchestrator constant (operator-controlled wording). | `orchestrator/main.py` `PROCEDURAL_BLOCK_TITLE`; [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) §7.3. |
| 2 | Chat remains healthy when capture disabled or procedural data missing (**IT7.5**, **IT7.6**). | Integration run log. |

**Sign-off:** QA run id / date: _______________

---

## T7R.5 — Release readiness packet (one page)

Deliver to JPO (Documentation Agent can assemble):

| Section | Content |
|---------|---------|
| **Summary** | Twin v2 demo ready: yes / no |
| **FR pass/fail** | Table: IT7.1–IT7.6 + critical UTs |
| **Open risks** | e.g. LLM non-determinism, cold Ollama start |
| **Recommendation** | Ship demo / hold / needs follow-up |
| **LM3 (optional)** | Link to LM3.1 script output + LM3.3 benchmark table |

**Sign-off:** JPO name / date: _______________

---

## Quick command reference (DEV)

```bash
# Orchestrator twin ingest tests
cd orchestrator && PYTHONPATH=. pytest tests/test_identity_and_values_prompt.py -q

# Gateway twin controller tests
dotnet test api-gateway/EvolveChat.ApiGateway.Tests/EvolveChat.ApiGateway.Tests.csproj

# Stack integration (requires GATEWAY_URL + docker-compose)
cd deployment/tests && pytest it7_twin_v2.py -v
```

On Windows PowerShell, set `PYTHONPATH` for pytest:

```powershell
cd orchestrator; $env:PYTHONPATH='.'; pytest tests/test_identity_and_values_prompt.py -q
```
