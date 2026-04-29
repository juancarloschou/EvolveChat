# EvolveChat — Twin IA Core (Authoritative)

This document is the **authoritative functional source** for Twin IA planning and execution.

## 1. Document policy

- **Primary (authoritative):** `docs/FUNCIONAL_TWIN_IA_CORE.md` (this file).
- **Secondary (reference archive):** `docs/FUNCIONAL_TWIN_IA.md`.
  - `FUNCIONAL_TWIN_IA.md` is preserved as a long-form brainstorm / raw ideation record.
  - Use it for consultation only when additional context is needed.

## 2. Scope lock (current)

### In scope
- Personal Twin IA for one operator (local-first).
- Deterministic ingest outcomes and clear admin visibility.
- Privacy-first capture controls (explicit ON/OFF, minimal payload).
- Procedural hints in chat with graceful fallback.
- Contract-first alignment between backend/frontend/docs.

### Out of scope (for this cycle)
- AGI-style or open-ended autonomy objectives.
- Covert capture / unrestricted telemetry.
- Unbounded multi-tenant expansion.
- Un-gated continuous weight updates in production.

## 3. Functional requirements (FR)

- **FR-1 — Ingest status determinism:** `/v1/twin/events` returns stable taxonomy for outcomes and errors.
- **FR-2 — Privacy and control:** explicit capture OFF state blocks ingest and is visible in admin.
- **FR-3 — Procedural value quality:** procedural context appears with consistent message style and low-noise aggregation.
- **FR-4 — Cross-module consistency:** API contracts, QA plan, onboarding, and backlog remain synchronized.

## 4. QA risk register (baseline)

| Risk | Impact | Mitigation |
|------|--------|------------|
| Scope expansion into AGI-style objectives | Delivery failure | Keep strict in-scope list and phase gate approvals |
| Ingest payload ambiguity | UI inconsistency | Deterministic status taxonomy and contract tests |
| Privacy concerns | Trust and adoption risk | Data minimization + clear capture copy + explicit OFF state |
| Procedural context quality noise | Low visible value | Message style standard and curated aggregation logic |
| Cross-module drift | Rework | Contract-first updates + docs sync checklist |

## 5. Sign-off checklist (JPO Ready)

- [ ] FR-1 to FR-4 passed with evidence.
- [ ] UT/IT evidence linked to task IDs.
- [ ] Demo script executed and recorded.
- [ ] `API_CONTRACTS`, QA plan, and onboarding docs aligned.
- [ ] Open risks documented with owner and next action.

## 6. DEV execution order (what to do now)

### Batch A — Product UX and contract stability
1. `T7V2.1` Onboarding/consent copy.
2. `T7V2.2` Ingest acknowledgment taxonomy + tests.
3. `T7V2.3` Procedural hint message pack.
4. `T7V2.4` Twin v2 demo script messages.

### Batch B — Local model baseline
1. `LM3.1` Hardware profiling runbook/script.
2. `LM3.2` `<10B` model matrix (8GB VRAM + 64GB RAM scenarios).
3. `LM3.3` Ollama benchmark gate and model decision rule.

### Batch C — Productization gates
1. `T7R.1` scope lock from this document.
2. `T7R.2` contract lock for ingest outcomes/settings branches.
3. `T7R.3` idempotent ingest evidence.
4. `T7R.4` procedural quality/fallback hardening.
5. `T7R.5` release readiness packet.

## 7. Task ownership

- **Implementer:** code + tests + contract updates.
- **Documentation Agent / QA:** docs sync + QA evidence + risk updates.
- **JPO:** scope gates, priority decisions, sign-off.
- **Architect:** architecture coherence and boundary checks.

## 8. References

- `docs/BACKLOG.md`
- `docs/BACKLOG_DEMO_2_WEEKS.md`
- `docs/QA_AND_TEST_PLAN.md`
- `docs/AGENT_ROLES_AND_ONBOARDING.md`
- `docs/API_CONTRACTS.md`
- `docs/ETHICS_AND_TRACEABILITY.md`
- `docs/DEMO_SCRIPT_MESSAGES.md`
- `docs/NAMING_AND_BRANDING.md`

---

## 9. How Twin IA gets data from operator work

Yes, Twin IA can learn from what you do on your computer, but only through a **consented local agent** and a **strict allowlist** of captured signals.

### 9.1 Capture model (local-first)

- A local `personal-agent` runs on operator machines and emits structured events.
- Capture is active only when `capture_enabled = true`.
- Agent sends metadata-first payloads to `POST /v1/twin/events`.

### 9.2 Allowed capture signals (Phase current)

- IDE/workflow metadata:
  - file save event,
  - language/framework tag,
  - branch/commit metadata,
  - command category (build/test/run).
- Outcome signals:
  - build/test pass/fail,
  - retry count,
  - rollback marker.
- Explicit operator feedback:
  - accepted suggestion / rejected suggestion.

### 9.3 Restricted / blocked by default

- Full file contents.
- Secrets/tokens/credentials.
- Raw full-screen recording.
- Unfiltered browser/email content.

### 9.4 Event schema baseline

```json
{
  "client_event_id": "uuid",
  "ts": "2026-04-23T15:10:00Z",
  "source": "cursor_extension",
  "event_type": "code_save",
  "project": "api-gateway",
  "language": "csharp",
  "action": "edit_controller",
  "outcome": "test_pass",
  "metadata": {
    "duration_ms": 420000,
    "retry_count": 1
  }
}
```

---

## 10. Learning and reinforcement algorithm (recommended)

For this product scope, use a **hybrid staged algorithm** instead of full online RL on base weights.

### 10.1 Online loop (safe, immediate)

1. Ingest events -> normalize -> deduplicate (`idempotency_key`, `client_event_id`).
2. Build procedural aggregates ("how operator tends to solve X").
3. Generate/update procedural hints.
4. Inject hints into chat when enabled.

This gives immediate value without risky model-weight updates.

### 10.2 Reward model (event-level)

Use a bounded reward score in `[-1, +1]`:

- Positive components:
  - successful build/test (+),
  - low retries (+),
  - explicit acceptance of suggestion (+).
- Negative components:
  - failed run/test (-),
  - rollback (-),
  - explicit rejection/correction (-).

Example formula (versioned):

`reward = 0.35*outcome + 0.25*explicit_feedback + 0.20*efficiency + 0.20*stability`

Where each term is normalized to `[-1, +1]`.

**Implementation status (Architect 2026-04-24):** Memory Engine persists **`twin_reward_v1`** — a minimal deterministic mapping (outcome + retry proxy) with `reward_score` in `[-1, +1]` and `reward_formula_id` on each event. That satisfies TCI.7 for the current demo cycle without implying a full multi-term reward policy. The weighted expression above is the **target specification for `twin_reward_v2`**: introduce it only when the learning path reads distinct normalized terms; bump formula id and update contracts whenever weights or inputs change.

### 10.3 Policy update strategy (current cycle)

- **Primary:** retrieval + procedural hint ranking updates (no base-model training).
- **Secondary (offline batch):** create curated training examples for LoRA/prompt updates.
- **Not in this cycle:** ungated continuous production fine-tuning.

### 10.4 Why this is the right algorithm now

- Stable for 2-month delivery.
- Traceable and auditable for QA.
- Preserves rollback safety.
- Delivers visible UX improvement quickly.

---

## 11. UX design requirements for Twin IA

### 11.1 UX principles

- Always show capture state (ON/OFF) clearly.
- Use deterministic status messages, not ambiguous text.
- Keep operator agency explicit ("You can disable capture anytime").
- Explain why a hint appeared ("Observed from your recent workflow patterns").

### 11.2 Required UI states

- `capture_enabled`
- `capture_disabled` (settings / admin toggle state, not the ingest HTTP `status_code`)
- `ingest_accepted` (maps to API `status_code: accepted`)
- `ingest_ignored_capture_disabled` (maps to API `status_code: ignored_capture_disabled`)
- `ingest_unauthorized` (maps to HTTP 401 + `detail.status_code: unauthorized`)
- `procedural_hints_applied`
- `procedural_hints_unavailable_fallback`

### 11.3 UX anti-patterns to avoid

- Hidden capture behavior.
- Vague ingest results.
- Overclaiming ("I fully understand everything you do").
- Overlong procedural blocks that reduce chat clarity.

---

## 12. QA design checks for the algorithm and UX

### 12.1 Data-capture QA checks

- Verify blocked fields never reach ingest storage.
- Verify capture OFF blocks persistence and returns deterministic ignored status.
- Verify idempotency prevents duplicate event learning effects.

### 12.2 Learning QA checks

- Same event sequence yields same aggregate hints (determinism).
- Reward score remains in bounds and is versioned.
- Ranking changes only when evidence threshold is met.

### 12.3 UX QA checks

- Each backend status maps to a unique UI state.
- Procedural block appears only when enabled and data is available.
- Fallback path keeps chat usable with no error exposure to end user.

---

## 13. Implementation guidance by phase

### Phase 1 (now)
- Build reliable capture + deterministic ingest + procedural hints + UX states.

### Phase 2
- Add richer event semantics and confidence scoring.

### Phase 3
- Add curated offline LoRA adaptation and policy evaluation dashboard.
