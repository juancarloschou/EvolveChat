# EvolveChat — Architecture Manual

This manual summarizes the architecture for operators, developers, and reviewers.

## 1. System overview

Main flow:

1. Frontend (`frontend`) sends user request to API Gateway.
2. API Gateway (`api-gateway`) forwards to Orchestrator.
3. Orchestrator (`orchestrator`) builds prompt with identity/values/rules/procedural hints.
4. LLM Runtime (`llm-runtime`) generates response.
5. Memory Engine (`memory-engine`) stores and retrieves state.
6. Learning Engine (`learning-engine`) updates rules/examples from feedback.

## 2. Core modules and responsibilities

- `frontend`: chat/admin UX, feedback actions, twin controls.
- `api-gateway`: public API surface and routing.
- `orchestrator`: request orchestration and prompt composition.
- `memory-engine`: episodic/twin/procedural storage.
- `learning-engine`: training examples, rules, reward-related utilities.
- `llm-runtime`: model inference and adapter management.
- `personal-agent`: local event capture (VS Code extension and related docs).
- `deployment`: compose stack, scripts, integration tests.

## 3. Twin IA path (Epic 7)

Twin event flow:

1. Local agent emits work events.
2. Gateway endpoint `/v1/twin/events` receives batch.
3. Orchestrator applies capture/auth logic and forwards to memory.
4. Memory stores events and updates procedural aggregates.
5. Chat path injects procedural block when enabled and available.

Deterministic ingest states:

- `accepted`
- `ignored_capture_disabled`
- `idempotent`
- `unauthorized` (auth-enabled mode)

## 4. Data and memory model

Main stores:

- Episodic conversation turns
- Identity and values context
- Work events and procedural hints
- Optional vectors/adapters (advanced tracks)

## 5. Safety, privacy, and scope boundaries

- Operator control is mandatory for capture.
- Avoid secrets/raw sensitive data in event payloads.
- Out-of-scope for this cycle:
  - AGI-style expansion
  - unrestricted telemetry
  - ungated continuous production fine-tuning

## 6. Testing and gates

Primary verification tracks:

- Unit tests by module
- Integration tests (`deployment/tests`)
- Twin IA gates and evidence in:
  - `docs/QA_AND_TEST_PLAN.md` (§12 and §13)
  - `docs/T7R_PRODUCTIZATION_GATES.md`

## 7. What “done” looks like

Twin core sign-off should include:

- FR-1..FR-4 verdict with evidence
- IT7/UT7 results and notes
- open risks and owners
- release recommendation

## 8. Related docs

- `docs/ARCHITECTURE.md`
- `docs/MEMORY_MODEL.md`
- `docs/API_CONTRACTS.md`
- `docs/FUNCIONAL_TWIN_IA_CORE.md`
