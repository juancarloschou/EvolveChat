# JPO — Tareas para el equipo (current)

**Dónde revisar tus tareas:** Un solo archivo — **docs/TEAM_TASKS_CURRENT.md**. Cada rol mira su sección:

| Rol | Sección | Dónde revisar |
|-----|---------|----------------|
| Implementer | §2.1 | Tareas actuales y siguiente batch; prompts en IMPLEMENTER_ASSIGNMENTS §3 |
| Architect | §2.2 | Onboarding ✅. Siguientes tareas: tras O2.4/LE2.1/IT2.x revisar ARCHITECTURE y ARCHITECT_TO_JPO_MESSAGE; mantener coherencia con BRAIN. |
| Documentation Agent (Doc/QA) | §2.3 | Ejecutar pruebas en módulos básicos; mantener informe único; comprobar calidad. Checklist de 7 tareas (§2.3). Autoevaluación: DOCUMENTATION_AGENT_SELF_REVIEW. |
| JPO | §2.4 | Evaluar entregas; asignar siguiente batch; PROJECT_STATUS_REPORT y calendario |

**Single source of truth for task status:** [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1. When status changes, §1 is updated **first** (by JPO). QA keeps PROJECT_STATUS_REPORT and this file aligned with §1.

**Fecha:** 24 April 2026 (última sincronización mensajería Twin)  
**Avance:** PMV **IT1.x + IT2.x** ✅. **Twin IA:** **TCI.1–TCI.9** ✅ en código; **gate abierto:** **IT7** (stack + `it7_twin_v2.py`), **TCI.10**, **T7R** — ver §2.0, [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1, [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) §1.1. **LM3.1–LM3.3** ✅. Roadmap: [ROADMAP_DEMO.md](ROADMAP_DEMO.md).  

**Roles:** Implementer, Architect, Documentation Agent (Doc/QA), JPO.

**Tareas actuales por rol (resumen):**

| Rol | Sección | Tareas actuales |
|-----|---------|-----------------|
| **Implementer** | §2.1 | **TCI.1–TCI.9** ✅ en código (UT/module tests en repo). **Siguiente:** cerrar **TCI.10** (última revisión contrato/docs si Doc/JPO marcan gap); cualquier consumidor futuro de `work_events` en learning-engine debe usar `training.twin_work_events` (cohorte por `reward_formula_id`, ARQ §8). **LoRA** en pausa hasta sign-off Twin. Ver [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1. |
| **Architect** | §2.2 | Sin bloqueo. Opcional tras sign-off Twin: revisar `ARCHITECTURE.md` Epic 7 / twin flow si el JPO lo pide. |
| **Documentation Agent (QA)** | §2.3 | **Prioridad:** ejecutar suite **IT7** (`deployment/tests/it7_twin_v2.py`, stack + `GATEWAY_URL`) y reflejar pass/fail en [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) + alinear §1. Checklist §2.3. |
| **JPO** | §2.4 | **Confirmar** tabla Twin en [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 (marcar evidencia IT7 cuando QA la aporte); **TCI.10** + paquete **T7R.5**; luego reanudar orden opcional LoRA si aplica. |

El detalle completo, prompts copy-paste y referencias están en cada §2.x más abajo. El Implementer tiene además [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1 (estado) y §3 (prompts por batch).

---

## 1. Resumen de avance

| Área | Estado |
|------|--------|
| **Semana 1** | Cerrada: F1.1–F1.2, G1.1–G1.3, O1.1–O1.2, L1.1, M1.1–M1.3, D1.1–D1.2, **IT1.1–IT1.3** ✅ (2026-02-07; QA run). |
| **Semana 2** | O2.3, O2.4 ✅; G2.3, F2.2 ✅; LE2.2 ✅; LE2.1 ✅, LE2.3 ✅ (7 Feb); D2.1 ✅, D2.2 ✅; IT2.1–IT2.4 ✅; DX.1–DX.3 ✅. Pendiente opcional (en pausa): F2.3, L2.1, M2.1 — pista LoRA on hold para probar demo. |
| **Objetivo O4 (identidad/valores)** | Cumplido en código (identidad y reglas fijas en prompt). |

---

## 2. Tareas por rol

### 2.0 Mensajería copy-paste — Twin IA (2026-04-24)

Usar en chat interno, PR o correo cuando haga falta alinear al equipo tras ARQ §8 y la entrega TCI en código.

**Para JPO**

> Twin IA: en `IMPLEMENTER_ASSIGNMENTS.md` §1 la tabla **Twin IA Core** ya refleja **TCI.1–TCI.9** como Done con rutas de evidencia UT/módulo; **TCI.10** sigue In progress hasta tu paquete de sign-off FR-1..FR-4. Necesito que **QA** ejecute `deployment/tests/it7_twin_v2.py` con el stack y documente pass/fail para cerrar el gate IT7. Después: **T7R** ([T7R_PRODUCTIZATION_GATES.md](T7R_PRODUCTIZATION_GATES.md)) y decisión sobre reanudar LoRA.

**Para Documentation Agent / QA**

> Por favor ejecuta **IT7.1–IT7.11** según `deployment/tests/README.md` (variables `GATEWAY_URL`, etc.) y actualiza `PROJECT_STATUS_REPORT.md` §1–§2 y `IMPLEMENTER_ASSIGNMENTS.md` §1 con el resultado. Revisa `QA_AND_TEST_PLAN.md` §13 frente al código. Motor en memory-engine: `pip install -r memory-engine/requirements.txt` antes de pytest local.

**Para Implementer**

> Seguir [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §8: no cambiar semántica de `twin_reward_v1`. Si añades un batch que lea `work_events` desde Mongo o export JSONL, filtra/agrupa por `reward_formula_id` usando `learning-engine/training/twin_work_events.py`. Cierre **TCI.10**: solo si Doc/JPO señalan desalineación en `API_CONTRACTS.md` / `MEMORY_MODEL.md`.

**Para Architect (ARQ)**

> Sin nueva pregunta abierta: §6.2 contestada. Opcional: tras sign-off Twin, un pase de coherencia `ARCHITECTURE.md` § Epic 7 si el JPO lo solicita.

---

### 2.1 Implementer

**Estado (2026-04-24):** LE2.1, D2.1, **DX.1–DX.3**, **LE2.3**, **LM3.1–LM3.3** ✅ Done. **Twin IA Core:** **TCI.1–TCI.9** implementados en repo (ver §1 [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md)); **pendiente** cierre **TCI.10**, evidencia **IT7** con stack, checklist **T7R**. ARQ §8 y §6.2 contestada: [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §8, [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) §6.2–§6.3.

**Regla de coordinación (team mode):** Si una tarea está **ready** y sin bloqueos, el equipo puede autoasignarla desde backlog sin esperar asignación explícita del JPO. Escalar al JPO cuando haya conflicto de prioridad, cambio de alcance o bloqueo.

**Prompts copy-paste:** Ver [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §3 cuando JPO asigne el siguiente batch.

---

### 2.2 Architect (ARQ)

**Tareas asignadas por prioridad (JPO 7 Feb 2026):**

| Prioridad | Tarea | Descripción | Cuándo |
|-----------|--------|-------------|--------|
| **1** | **Actualizar ARCHITECT_TO_JPO_MESSAGE** | Estado actual: demo listo (7/7 PMV, IT1.x+IT2.x passed); batches opcionales asignados (LE2.3 → L2.1 → F2.3 → M2.1). Deuda/riesgos y próximos pasos. | Inmediato / recurrente |
| **2** | **Tras LE2.3 o L2.1** | Revisar ARCHITECTURE §4 (flujo LoRA: learning-engine → llm-runtime); DEPENDENCIES_MATRIX; actualizar ARCHITECT_TO_JPO_MESSAGE. | Cuando Implementer entregue LE2.3 o L2.1 |
| **3** | **Tras F2.3 o M2.1** | Revisar ARCHITECTURE y API_CONTRACTS (LoRA UI, vector store); DEPENDENCIES_MATRIX si hay nuevos servicios. | Cuando Implementer entregue F2.3 o M2.1 |
| **4** | **Coherencia BRAIN_ARCHITECTURE_SCIENCE** | Si se extiende modelo (Perception, Belief, Metacognition), alinear ARCHITECTURE. | Cuando se extienda |

**Estado (JPO 6 Feb 2026):** O2.4 entregado; Architect ya añadió ARCHITECTURE §4.3 (Functional emotions). Detalle por fase en [ROADMAP_DEMO.md](ROADMAP_DEMO.md) §3.3.

**Onboarding (hecho, reporte ARQ):** Leer ARCHITECT_ROLE, ARCHITECTURE, PROJECT_STATUS_REPORT ✅. Flujo Identity & values y Prompt tuning ✅. ARCHITECTURE §4.2 y §5, DEPENDENCIES_MATRIX, API_CONTRACTS ✅. Deuda/riesgos en [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md) ✅.

**Informe Architect (6 Feb 2026) — tareas realizadas:**

| Tarea (§2.2 TEAM_TASKS_CURRENT) | Estado |
|---------------------------------|--------|
| Leer ARCHITECT_ROLE, ARCHITECTURE, PROJECT_STATUS_REPORT | ✅ Hecho (en turno anterior y este) |
| Comprobar flujo Identity & values, Prompt tuning | ✅ Hecho: código y docs alineados |
| Actualizar ARCHITECTURE si hace falta | ✅ Hecho: §4.2 Prompt tuning + nota de resilience |
| Comprobar API_CONTRACTS y DEPENDENCIES_MATRIX | ✅ Hecho: contratos OK; DEPENDENCIES_MATRIX actualizado (orchestrator → learning-engine; paso 8) |
| Anotar deuda/riesgos para JPO | ✅ Hecho: en ARCHITECT_TO_JPO_MESSAGE §3 y §5 |

**Avance:** Arquitectura coherente con el código. Flujos Identity & values (§4.1) y Prompt tuning (§4.2) documentados. O2.3 implementado en orchestrator (GET /rules + append a prompt); pendiente solo verificación y actualización de estado por JPO. **Entregables:** ARCHITECTURE, DEPENDENCIES_MATRIX, ARCHITECT_TO_JPO_MESSAGE, ARCHITECT_INDICACIONES_IMPLEMENTER (§5) actualizados. **Bloqueos / dudas:** Ninguno.

**Comunicación:** JPO — todo en [ARCHITECT_TO_JPO_MESSAGE.md](ARCHITECT_TO_JPO_MESSAGE.md). Implementer — todo en [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) §5. Documentation Agent — cuando el JPO marque O2.3 Done, actualizar PROJECT_STATUS_REPORT e IMPLEMENTER_ASSIGNMENTS según su checklist.

**Mensajes cortos (copy-paste):**

- **Para JPO:** "Estado y recomendaciones en docs/ARCHITECT_TO_JPO_MESSAGE.md: verificar O2.3 en código y marcar Done en §1; siguientes batches IT1.x (run/mark Done), O2.4, LE2.1, IT2.x."
- **Para Implementer:** "Twin IA: [ARCHITECT_INDICACIONES_IMPLEMENTER.md](ARCHITECT_INDICACIONES_IMPLEMENTER.md) **§8** (reward `twin_reward_v1`, cohortes `reward_formula_id`). **TCI.1–TCI.9** en código — siguiente: gaps de **TCI.10** si Doc/JPO los marcan; consumidores batch → `training/twin_work_events.py`. Histórico O2.3: §5."

---

**Rol:** Revisar y mantener coherencia de arquitectura; no implementar código de aplicación.

**Siguientes tareas (trabajo recurrente):**

| # | Tarea | Cuándo |
|---|--------|--------|
| 1 | **Tras O2.4 (emociones):** Revisar ARCHITECTURE; si orchestrator inyecta estado emocional en prompt, añadir §4 "Functional emotions" o ref. BRAIN_ARCHITECTURE_SCIENCE §8. Actualizar ARCHITECT_TO_JPO_MESSAGE. | Cuando O2.4 entregado |
| 2 | **Tras LE2.1 (training examples):** Revisar ARCHITECTURE y DEPENDENCIES_MATRIX (flujo feedback → training example; memory ↔ learning). Actualizar §4; anotar en ARCHITECT_TO_JPO_MESSAGE. | Cuando LE2.1 entregado |
| 3 | **Tras IT2.x o flujos nuevos:** Comprobar ARCHITECTURE §4 y API_CONTRACTS (E2E feedback, prompt tuning, admin). Actualizar DEPENDENCIES_MATRIX si hay nuevos servicios. | Cuando IT2.x en código |
| 4 | **Mantener ARCHITECT_TO_JPO_MESSAGE:** Actualizar estado, deuda/riesgos y recomendaciones. O2.3 ya ✅ en §1; siguiente: IT1.x run, O2.4, LE2.1, IT2.x. | Tras cada revisión / batch |
| 5 | **Coherencia BRAIN_ARCHITECTURE_SCIENCE:** Si se añaden capas (Perception, Belief, Metacognition), alinear ARCHITECTURE. | Cuando se extienda modelo cerebral |

**Prompt copy-paste (siguiente revisión, p. ej. tras O2.4 o LE2.1):**

```
You are the Architect for EvolveChat. Your role is to keep architecture coherent and documented; you do not implement application code.

Next tasks: (1) Read PROJECT_STATUS_REPORT and IMPLEMENTER_ASSIGNMENTS §1 for current status. (2) If a new batch was delivered (e.g. O2.4, LE2.1), update ARCHITECTURE §4 and DEPENDENCIES_MATRIX if needed. (3) Update ARCHITECT_TO_JPO_MESSAGE with status, debt/risks, and recommendations for the JPO.

@docs/ARCHITECT_ROLE.md @docs/ARCHITECTURE.md @docs/PROJECT_STATUS_REPORT.md @docs/IMPLEMENTER_ASSIGNMENTS.md @docs/API_CONTRACTS.md @docs/DEPENDENCIES_MATRIX.md @docs/ARCHITECT_TO_JPO_MESSAGE.md @docs/BRAIN_ARCHITECTURE_SCIENCE.md
```

---

### 2.3 Documentation Agent (Doc / QA)

**Identidad y objetivos:** Ver [DOCUMENTATION_AGENT_SELF_REVIEW.md](DOCUMENTATION_AGENT_SELF_REVIEW.md). Principal: documentación técnica, trazabilidad y ética alineadas con IMPLEMENTER_ASSIGNMENTS; PROJECT_STATUS_REPORT = informe único. Secundario QA: QA_AND_TEST_PLAN, coordinación JPO/Implementer, validación ética. Secundario planning: PLANNING_MARKETING_AND_QA, MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.

**Responsabilidades QA (explícitas):**
1. **Ejecutar pruebas en los módulos básicos** — según [QA_AND_TEST_PLAN.md](QA_AND_TEST_PLAN.md) §2: frontend (`npm test`), api-gateway (`dotnet test`), orchestrator / memory-engine / learning-engine (`pytest`); opcionalmente `deployment/tests/` cuando el stack esté arriba. Reportar pass/fail o bloqueos.
2. **Mantener el informe único de estado** — [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md): actualizarlo cuando cambie IMPLEMENTER_ASSIGNMENTS §1 o haya entregas; que §1, §2, §5 y §6 estén alineados con §1 (sin discrepancias tipo O2.3 vs LE2.2).
3. **Comprobar la calidad de lo implementado** — tras cada entrega (o en revisión periódica): verificar criterios de aceptación y DoD; comprobar que docs y estado coinciden con §1; corregir discrepancias y documentar en DOCUMENTATION_AGENT_SELF_REVIEW si aplica.

**Fuente de verdad:** IMPLEMENTER_ASSIGNMENTS §1. O2.3 ✅; próximos pasos: IT1.x run (luego JPO marca Done), O2.4, LE2.1, IT2.x. **Demo value (ARQ):** DX.1–DX.3 en BACKLOG §3.8 y DEMO_FLOW_VALUE.md; cuando el Implementer los entregue, QA valida contra DEMO_FLOW_VALUE y criterios §3.8.

**Tareas QA (checklist cada ejecución o tras entregas):**

| # | Tarea | Cuándo |
|---|--------|--------|
| 1 | **Leer IMPLEMENTER_ASSIGNMENTS §1** — confirmar Done / Not started; alinear toda la documentación con §1 (ej. O2.3 ✅, IT1.x pendientes run). | Cada ejecución |
| 2 | **Ejecutar pruebas en módulos básicos** — frontend, api-gateway, orchestrator, memory-engine, learning-engine (QA_AND_TEST_PLAN §2); deployment/tests/ si aplica. Reportar resultado o bloqueos. | Cada ejecución QA / tras cambios |
| 2b | **Demo validation** (cuando JPO asigne) — ejecutar demo en http://localhost:3000 según DEMO_SCRIPT_MESSAGES.md; checklist en QA_AND_TEST_PLAN §6.9; reportar pass/fail por paso al JPO; anotar bloqueos o bugs. | Cuando JPO asigne validación demo |
| 3 | **Actualizar PROJECT_STATUS_REPORT** — §1 Resumen, §2 Estado tareas, §5 Bloqueos, §6 Próximos pasos según §1. Crear/mantener informe único de estado. | Cuando §1 o entregas cambien |
| 4 | **Actualizar PLANNING_MARKETING_AND_QA** — §2.1 estado y §2.2 próximos pasos (O2.3 ✅; IT1.x run/mark Done; siguiente O2.4, LE2.1, IT2.x). | Cuando cambie estado o batch |
| 5 | **Actualizar CRONOGRAMA_DEMO y TEAM_TASKS_CURRENT** — batch actual y siguiente (IT1.x run, O2.4, LE2.1, IT2.x). | Cuando cambie estado |
| 6 | **Tras cada entrega del Implementer** — **comprobar calidad** (criterios de aceptación, DoD); aplicar QA_AND_TEST_PLAN §6.7 (ARCHITECTURE, API_CONTRACTS, READMEs, etc.); trazabilidad si hay tests nuevos. | Tras entrega |
| 7 | **Usar solo PROJECT_STATUS_REPORT** para estado, estimaciones, alcance y bloqueos en mensajes al JPO o coordinación. | Siempre |

**Autoevaluación:** [DOCUMENTATION_AGENT_SELF_REVIEW.md](DOCUMENTATION_AGENT_SELF_REVIEW.md) — identidad, progreso, corrección O2.3/LE2.2, qué falta, checklist próxima ronda.

---

### 2.4 JPO

**Tareas actuales:** PMV demo core ✅. **Prioridad inmediata (2026-04-24):** cerrar **Twin IA Core** — evidencia **IT7** (`deployment/tests/it7_twin_v2.py`), **TCI.10** (sign-off FR + docs), paquete **T7R** — ver §2.0 y [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1. **LM3.1–LM3.3** ✅ ya entregados.

**Nota planificación:** El orden histórico **T7V2.1 → T7V2.4** luego **LM3** quedó en gran parte cubierto por la ola **TCI** en código; usa la tabla siguiente como referencia de alcance; la fuente de verdad de estado Twin está en **§1** de IMPLEMENTER_ASSIGNMENTS.

**Execution order (referencia `FUNCIONAL_TWIN_IA_CORE.md`):** producto Twin = consentimiento + ingest determinista + calidad procedural antes de pulir reward; ARQ §8.

**Tareas opcionales / siguientes — orden de importancia (JPO asigna en este orden):**

| Orden | Task | Módulo | Descripción | Dependencias |
|-------|------|--------|-------------|--------------|
| 1 | **T7V2.1** | frontend + docs | Consent/onboarding copy with clear capture ON/OFF semantics. | — |
| 2 | **T7V2.2** | orchestrator + gateway + tests | Deterministic ingest statuses + tests (`accepted`, `ignored_capture_disabled`, `unauthorized`). | T7V2.1 |
| 3 | **T7V2.3** | orchestrator + docs | Procedural hints message standard aligned with branding/ethics. | T7V2.2 |
| 4 | **T7V2.4** | docs/demo | Twin flow demo script messages with expected outputs. | T7V2.3 |
| 5 | **LM3.1** | deployment/scripts/docs | PowerShell hardware profiling runbook/script (CPU, RAM, GPU, VRAM, `nvidia-smi`). | T7V2.4 |
| 6 | **LM3.2** | llm-runtime/docs | Local model matrix `<10B` for 8GB VRAM and 64GB RAM scenarios. | LM3.1 |
| 7 | **LM3.3** | deployment/docs | Ollama benchmark commands + model decision gate (quality/speed). | LM3.2 |
| 8 | **LE2.3** | learning-engine | LoRA training script (optional) | After Twin + LM3 baseline is accepted |
| 9 | **L2.1** | llm-runtime | LoRA adapter load/list/rollback | After LE2.3 if LoRA remains in scope |
| 10 | **F2.3** | frontend | LoRA version + rollback UI | Uses L2.1 API |
| 11 | **M2.1** | memory-engine | Vector store (Qdrant/FAISS), optional | Independent; RAG |

**Prioridad de batches ya cerrados (referencia):**

| Prioridad | Batch | Descripción | Para qué sirve |
|-----------|--------|-------------|----------------|
| 0 | **IT1.x (run)** | ✅ Done (2026-02-07; QA run — 9 ITs passed). JPO marcó IT1.1–IT1.3 Done en §1. | E2E chat, memoria, health cerrados. |
| 1 | **DX.3** | ✅ Done (JPO eval 2026-02-07). Memoria del error en learning-engine. | — |
| 2 | **D2.2** | ✅ Done (JPO eval 2026-02-07). Compose completo, demo en un comando. | — |
| 3 | **O2.4** | ✅ Done. Emociones funcionales en orchestrator. | — |
| 4 | **IT2.1–IT2.4** | ✅ Done (JPO eval 2026-02-06). | — |
| 5 | **LE2.1** | ✅ Done (JPO eval 2026-02-07). | — |
| 6 | **D2.1** | ✅ Done (CI pipeline). | — |
| 7 | **DX.1** | ✅ Done (acknowledgment tras 👎). | — |
| 8 | **DX.2** | ✅ Done (JPO eval 2026-02-07). Panel evolución en admin. | — |

**Cómo asignar:** Decir explícitamente al Implementer el siguiente batch por IMPLEMENTER_ASSIGNMENTS o este doc. **Asignación actual:** cierre **TCI.10** + **IT7** + **T7R**; después opcionales LoRA: **LE2.3** → **L2.1** → **F2.3** → **M2.1** si siguen en alcance.

- **Evaluar** entregas cuando el Implementer reporte (ej. README deployment/tests); actualizar [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md) §1.
- **IT1.x:** Cuando alguien ejecute los tests con el stack arriba y pasen, marcar IT1.1, IT1.2, IT1.3 ✅ Done en §1.
- Revisar [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md) y [CALENDAR_2_WEEKS_DEMO.md](CALENDAR_2_WEEKS_DEMO.md) para reuniones de avance.

---

## 3. Referencias

- **Roadmap demo (todas las tareas):** [ROADMAP_DEMO.md](ROADMAP_DEMO.md).
- **Mensajes JPO tras reporte ARQ (Implementer + QA):** [JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md](JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md).
- Estado y prompts: [IMPLEMENTER_ASSIGNMENTS.md](IMPLEMENTER_ASSIGNMENTS.md).
- Órdenes por rol: [JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md](JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md).
- Rol Architect: [ARCHITECT_ROLE.md](ARCHITECT_ROLE.md).
- Contexto equipo: [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md).
- Informe único de estado: [PROJECT_STATUS_REPORT.md](PROJECT_STATUS_REPORT.md).
