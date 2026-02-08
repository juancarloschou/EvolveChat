# EvolveChat — Backlog Completo Demo 2 Semanas (por Proyecto)

Backlog de tareas para la demo de 2 semanas, **organizado por proyecto** (módulo). Pensado para asignar agentes en paralelo (uno por tecnología) o en secuencia; incluye integración y pruebas unitarias/integradas.

**Relación con roles:** Ver [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md). Para implementar una tarea → rol **Implementer** + módulo indicado. Para evaluar avance → **JPO**. Para actualizar docs/tests/trazabilidad → **Documentation Agent**.

---

## 0. "Not implemented (for later)" — Map to this backlog

If you have **chat, memory, feedback capture** working and the following are **not yet implemented**, they are all **included** in this backlog. Use the task IDs below to pick "which User Story to do next".

| User Story | Backlog task(s) | Module | Notes |
|------------|------------------|--------|--------|
| **US2.2** (vector index) | **M2.1** | memory-engine | Semana 2, optional. Vector store (Qdrant/FAISS) for RAG. |
| **US2.3** (identity table) | **M1.2** | memory-engine | Semana 1. PostgreSQL identity table; get_identity(). |
| **US3.2** (training examples from error) | **LE2.1** | learning-engine | Semana 2. Build (input, wrong_output, desired_output) from 👎. |
| **US3.3** (LoRA adapters) | **LE2.3**, **L2.1** | learning-engine, llm-runtime | Semana 2. LE2.3 = train script; L2.1 = load/list/rollback. |
| **US3.4** (prompt tuning) | **LE2.2**, **O2.3** | learning-engine, orchestrator | Semana 2. Store rules; inject in prompt. |
| **US4.2** (values, moral filters) | **O2.2** | orchestrator | Semana 2. Values in prompt; optional post-filter. |
| **US4.3** (functional emotions) | **O2.4** | orchestrator | Semana 2. See new task O2.4 below. |
| **US5.2** (error dashboard) | **G2.3**, **F2.2** (extend) | api-gateway, frontend | Semana 2. List negative feedback/errors; admin UI. See G2.3 below. |
| **US5.3** (LoRA rollback) | **F2.3**, **L2.1** | frontend, llm-runtime | Semana 2. F2.3 = UI; L2.1 = load/rollback. |
| **US6.2** (CI/CD) | **D2.1** | deployment | Semana 2. Pipeline build + test. |
| **learning-engine** (whole module) | **LE2.1**, **LE2.2**, **LE2.3** | learning-engine | Semana 2. |

**Suggested order to implement next:** Identity (M1.2 + O2.1) → Feedback→training (LE2.1, LE2.2, O2.3) → Values (O2.2) → Emotions (O2.4) → Error dashboard (G2.3, F2.2) → LoRA (LE2.3, L2.1, F2.3) → CI/CD (D2.1).

---

## 1. Cómo usar este backlog

| Objetivo | Uso |
|----------|-----|
| **Paralelo por tecnología** | Asignar un chat (Implementer) por proyecto: Frontend, API Gateway, Orchestrator, etc. Cada uno toma las tareas de su columna en la tabla por semana. |
| **Todos juntos** | Un solo chat con contexto de varios módulos; seguir el orden de dependencias (p. ej. Orchestrator después de LLM/Memory). |
| **Integración y pruebas** | Tareas marcadas **[INT]** y la sección "Integración y pruebas" (final): tests integrados y E2E después de que los módulos correspondientes estén listos. |
| **Tests** | **UT** = unit test en el mismo módulo. **IT** = integration test (varios servicios). Cada tarea indica UT/IT cuando aplica. |

**Orden sugerido si trabajas secuencial:** Semana 1 → columna "Semana 1" por proyecto; luego integración Semana 1. Semana 2 → idem + integración Semana 2.

### 1.1 Arquitectura cerebral (Brain Architecture — referencia científica)

El núcleo cognitivo del sistema (Orchestrator + Memory + Learning) está alineado con [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md): **cognición**, **memoria** (episódica, semántica, identidad, vector), **identidad/self**, **valores/consciencia**, **aprendizaje**, **evolución**, **metacognición**. Al implementar, usar ese doc como vocabulario y criterio de aceptación.

| Pilar (science) | Tareas existentes en este backlog | Módulo |
|------------------|-----------------------------------|--------|
| **Memoria episódica** | M1.1, O1.2 | memory-engine, orchestrator |
| **Identidad / self-model** | M1.2, O2.1 | memory-engine, orchestrator |
| **Consciencia / valores** | O2.2 (valores en prompt, post-filter) | orchestrator |
| **Emociones funcionales** | O2.4 | orchestrator |
| **Aprendizaje / plasticidad** | LE2.1, LE2.2, O2.3 | learning-engine, orchestrator |
| **Evolución (versionado)** | evolution_version en M1.2; reglas LE2.2; LoRA L2.1 | memory-engine, learning-engine, llm-runtime |
| **Metacognición** | O2.4 (estado → estilo); opcional post-demo: capa explícita | orchestrator |

**Tareas futuras (post-demo, opcional):** Perception (detección de error, confianza, sentimiento), Belief system (store semántico de creencias), Metacognition explícita (self-monitor, cambio de estrategia, riesgo). Ver BRAIN_ARCHITECTURE_SCIENCE §2, §7, §8.

### 1.2 Demo value (demonstrar aprendizaje en la demo)

Objetivo: que **cualquier asistente vea** que el sistema **aprende del error** (comportamiento observable, no teoría). Flujo completo en **[DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md)** (4 capas: UX, backend, cerebro, prueba).

Tareas de backlog para cerrar la brecha entre implementación actual y narrativa de demo:

| ID | Módulo | Descripción | Prioridad |
|----|--------|-------------|-----------|
| **DX.1** | frontend / orchestrator | **Acknowledgment tras 👎:** Tras enviar feedback negativo, el usuario ve un mensaje de reconocimiento (ej. “Gracias. He registrado que mi respuesta era mejorable. Voy a aprender de esto.”). Puede ser: frontend muestra toast/mensaje tras POST /feedback 200; u orchestrator devuelve mensaje y frontend lo muestra. | Alta (demo script) |
| **DX.2** | frontend (admin) | **Panel evolución:** En admin, además de lista de errores, mostrar “evolución” o “aprendizaje aplicado”: reglas añadidas desde feedback y/o “aplicado a N respuestas”. Requiere que learning-engine (o gateway) exponga reglas recientes o resumen. | Alta (demo killer) |
| **DX.3** | learning-engine | **Memoria del error:** Al procesar 👎, guardar firma del error (problem_signature, mistake, correction, learned) y exponer para admin (lista “errores con corrección aprendida”). Opcional para PMV. | Media |

Orden sugerido: **DX.1** (acknowledgment) → **DX.2** (panel evolución) → **DX.3** (opcional). Dependen de O2.3, LE2.2, G2.3, F2.2 ya hechos.

---

## 2. Resumen por semana

### Semana 1 — Entregables

| Proyecto | Tareas principales | Entregable |
|----------|---------------------|------------|
| **frontend** | F1.1, F1.2 | Chat UI, session_id en estado |
| **api-gateway** | G1.1, G1.2, G1.3 | POST /chat, POST /feedback, GET /health |
| **orchestrator** | O1.1, O1.2 | POST /chat llama LLM; integración memoria (get/append turns) |
| **llm-runtime** | L1.1 | Servicio/uso Ollama; endpoint o proxy coherente con contrato |
| **memory-engine** | M1.1, M1.2, M1.3 | Episódico MongoDB (get/append); identidad PostgreSQL (get); feedback log |
| **learning-engine** | — | (Semana 2) |
| **deployment** | D1.1, D1.2 | Dockerfiles; docker-compose con servicios base |

**Integración Semana 1:** E2E chat (usuario envía mensaje → respuesta); historial en misma sesión; health checks.

### Semana 2 — Entregables

| Proyecto | Tareas principales | Entregable |
|----------|---------------------|------------|
| **frontend** | F2.1, F2.2, F2.3 | Feedback 👍/👎; admin historial y stats; (opcional) LoRA/rollback UI |
| **api-gateway** | G2.1, G2.2, G2.3 | GET /memory/history; GET /admin/stats; GET /admin/errors |
| **orchestrator** | O2.1, O2.2, O2.3, O2.4 | Carga identidad; valores/filtros; prompt tuning; emociones funcionales |
| **llm-runtime** | L2.1 | (Opcional) Cargar adaptador LoRA por versión; list/rollback |
| **memory-engine** | M2.1 | (Opcional) Vector store (Qdrant/FAISS) para RAG |
| **learning-engine** | LE2.1, LE2.2, LE2.3 | Ejemplos de entrenamiento desde feedback; reglas prompt; (opcional) script LoRA |
| **deployment** | D2.1, D2.2 | Pipeline CI (build+test); Compose completo para demo |

**Integración Semana 2:** Feedback persistido; prompt tuning aplicado; admin ve historial y errores; demo en un comando.

---

## 3. Tareas por proyecto

### 3.1 frontend

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **F1.1** | US1.1 | 1 | Chat UI: lista de mensajes, input, botón enviar. Llamar `POST /chat` con `message` y `session_id`. Mostrar respuesta. | Usuario escribe y ve una respuesta del modelo. | Sí (componente + api mock) | Sí (E2E chat) | Sí (tras G1.1/O1.1) |
| **F1.2** | US1.2 | 1 | Generar y mantener `session_id` (p. ej. UUID) en estado; enviarlo en cada POST /chat. | Misma sesión en toda la conversación. | Sí | — | Sí |
| **F2.1** | US3.1 | 2 | Botones 👍/👎 por mensaje asistente; al clicar llamar `POST /feedback` con session_id, message_id, positive. | Cada mensaje puede recibir feedback; request correcto. | Sí | Sí (feedback guardado) | Sí |
| **F2.2** | US1.3, US5.1, US5.2 | 2 | Página admin: historial (GET /memory/history), estadísticas (GET /admin/stats), **lista de errores/feedback negativo** (GET /admin/errors). | Admin ve conversaciones, métricas y listado de errores. | Sí | Sí | Sí |
| **F2.3** | US5.3 | 2 | (Opcional) UI mínima: versión de adaptador LoRA actual; botón rollback. | Admin ve versión y puede hacer rollback. | — | — | Sí |

**Docs de referencia:** [API_CONTRACTS.md](API_CONTRACTS.md), [frontend/README.md](../frontend/README.md), [frontend/INSTRUCTIONS.md](../frontend/INSTRUCTIONS.md).

---

### 3.2 api-gateway

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **G1.1** | US1.1 | 1 | `ChatController`: POST /chat que reenvía body al Orchestrator y devuelve su respuesta. Contrato según API_CONTRACTS. | Request/response igual que Orchestrator. | Sí | Sí [INT] | Sí (con O1.1) |
| **G1.2** | US3.1 | 1 | POST /feedback que reenvía al Orchestrator. | Feedback llega al backend. | Sí | Sí [INT] | Sí |
| **G1.3** | US6.x | 1 | GET /health (y opcionalmente comprobar Orchestrator). | 200 cuando el sistema está bien. | Sí | — | Sí |
| **G2.1** | US5.1 | 2 | GET /memory/history (query session_id); reenviar a Orchestrator o Memory. | Historial por sesión disponible. | Sí | Sí [INT] | Sí |
| **G2.2** | US1.3 | 2 | GET /admin/stats (conteos: conversaciones, mensajes, feedback +/-). | Admin obtiene estadísticas. | Sí | Sí [INT] | Sí |
| **G2.3** | US5.2 | 2 | GET /admin/errors (o /admin/feedback): lista de feedback negativo y/o errores clasificados (session_id, message_id, positive, timestamp, opcional error_type). | Admin puede revisar errores y feedback negativo. | Sí | Sí [INT] | Sí (Learning/Memory expone datos) |

**Docs de referencia:** [API_CONTRACTS.md](API_CONTRACTS.md), [api-gateway/README.md](../api-gateway/README.md), [api-gateway/INSTRUCTIONS.md](../api-gateway/INSTRUCTIONS.md).

---

### 3.3 orchestrator

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **O1.1** | US1.1 | 1 | POST /chat: recibir message + session_id; llamar a LLM (Ollama u otro); devolver response, session_id, message_id. Config LLM_BASE_URL. | Respuesta de modelo coherente. | Sí (mock LLM) | Sí [INT] | Sí (con L1.1) |
| **O1.2** | US1.2, US2.1 | 1 | Integrar memoria: antes de LLM, obtener últimos N turnos (Memory); después de respuesta, append turn (user, assistant, message_id). | Contexto de historial en prompt; turno guardado. | Sí (mock Memory) | Sí [INT] | Tras M1.1 |
| **O2.1** | US2.3, US4.1 | 2 | Cargar identidad (Memory) e inyectarla en el system prompt en cada request. | Respuestas reflejan identidad. | Sí | Sí [INT] | Tras M1.2 |
| **O2.2** | US4.2 | 2 | Añadir valores fijos al prompt (docs/IDENTITY_VALUES_EMOTIONS); opcional post-filtro de salida. | Respuestas alineadas con valores. | Sí | — | Sí |
| **O2.3** | US3.4 | 2 | Cargar reglas de prompt tuning (Learning o Memory); añadirlas al system prompt. | Reglas aplicadas en siguiente turno. | Sí | Sí [INT] | Tras LE2.2 |
| **O2.4** | US4.3 | 2 | Emociones funcionales: estado simple (confianza, duda, curiosidad) según contexto (feedback, certeza); inyectar en prompt o estilo de respuesta. | Estilo de respuesta refleja estado emocional. | Sí | — | Sí |

**Docs de referencia:** [MEMORY_MODEL.md](MEMORY_MODEL.md), [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md), [orchestrator/README.md](../orchestrator/README.md), [orchestrator/INSTRUCTIONS.md](../orchestrator/INSTRUCTIONS.md).

---

### 3.4 llm-runtime

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **L1.1** | US1.1 | 1 | Punto de inferencia: usar Ollama (recomendado demo) o servicio que acepte prompt y devuelva texto. Config MODEL/BASE_URL. Documentar uso. | Orchestrator puede obtener respuesta. | Opcional (mock) | Sí [INT] | Sí |
| **L2.1** | US3.3, US5.3 | 2 | (Opcional) Cargar adaptador LoRA por versión; listar versiones; soporte rollback. | Se puede cambiar versión de adaptador. | — | — | Tras LE2.3 |

**Docs de referencia:** [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md), [llm-runtime/README.md](../llm-runtime/README.md), [llm-runtime/INSTRUCTIONS.md](../llm-runtime/INSTRUCTIONS.md).

---

### 3.5 memory-engine

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **M1.1** | US2.1, US1.2 | 1 | Episódico (MongoDB): get_last_turns(session_id, N); append_turn(session_id, user_msg, assistant_msg, message_id). Esquema: session_id, messages[], updated_at. | Turnos guardados y recuperables. | Sí | Sí [INT] | Sí |
| **M1.2** | US2.3, US4.1 | 1 | Identidad (PostgreSQL): tabla identity (name, mission, tone, personality_traits, evolution_version). get_identity(). Una fila inicial EvolveChat. | Orchestrator puede leer identidad. | Sí | Sí [INT] | Sí |
| **M1.3** | US3.1 | 1 | Persistir feedback: session_id, message_id, positive, timestamp (Mongo o tabla). | Feedback disponible para Learning. | Sí | Sí [INT] | Sí |
| **M2.1** | US2.2 | 2 | (Opcional) Vector store (Qdrant/FAISS): indexar fragmentos; búsqueda por similitud para RAG. | Orchestrator puede recuperar por similitud. | — | — | Sí |

**Docs de referencia:** [MEMORY_MODEL.md](MEMORY_MODEL.md), [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md), [memory-engine/README.md](../memory-engine/README.md), [memory-engine/INSTRUCTIONS.md](../memory-engine/INSTRUCTIONS.md).

---

### 3.6 learning-engine

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **LE2.1** | US3.2 | 2 | A partir de feedback negativo + conversación: generar (input_context, wrong_output, desired_output) y guardar como ejemplo de entrenamiento. | Cada 👎 produce ejemplo. | Sí | Sí [INT] | Tras M1.3 |
| **LE2.2** | US3.4 | 2 | Almacenar reglas de prompt (ej. "evitar X", "preferir Y"); exponer lista actual a Orchestrator. | Orchestrator puede inyectar reglas. | Sí | Sí [INT] | Sí |
| **LE2.3** | US3.3 | 2 | (Opcional) Script LoRA: cargar base congelado, entrenar en ejemplos, guardar adaptador versionado; validación mínima. | Adapter entrenado y versionado. | — | — | Sí |

**Docs de referencia:** [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md), [learning-engine/README.md](../learning-engine/README.md), [learning-engine/INSTRUCTIONS.md](../learning-engine/INSTRUCTIONS.md).

---

### 3.7 deployment

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **D1.1** | US6.1 | 1 | Dockerfile por módulo: frontend, api-gateway, orchestrator, memory-engine (llm-runtime opcional si usas Ollama en host). | Imágenes construibles. | — | — | Sí |
| **D1.2** | US6.3 | 1 | docker-compose: MongoDB, PostgreSQL; servicios api-gateway, orchestrator, memory-engine, frontend. Variables en env.example. | `docker-compose up` levanta stack. | — | Sí [INT] | Tras D1.1 |
| **D2.1** | US6.2 | 2 | Pipeline CI (GitHub Actions o Azure DevOps): build y test por módulo en PR/push. | Build y tests automáticos. | — | — | Sí |
| **D2.2** | US6.3 | 2 | Compose completo para demo: todos los servicios; documentar un comando para ejecutar demo. | Demo funcional en un comando. | — | Sí [INT] | Sí |

**Docs de referencia:** [GETTING_STARTED.md](GETTING_STARTED.md), [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md), [deployment/CI-CD.md](../deployment/CI-CD.md), [deployment/README.md](../deployment/README.md).

---

### 3.8 Demo value (transversal — demostrar aprendizaje)

Ver [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) para el flujo completo y el guion de presentación.

| ID | US | Sem | Descripción | Criterio de aceptación | UT | IT | Paralelo |
|----|-----|-----|-------------|------------------------|----|----|----------|
| **DX.1** | Demo | 2 | Tras 👎, mostrar mensaje de reconocimiento al usuario (“Gracias. Voy a aprender de esto.”). Implementar en frontend (toast/mensaje tras POST /feedback 200) o con mensaje devuelto por backend y mostrado en UI. | Usuario ve confirmación de que el sistema ha registrado el error y va a aprender. | Sí | — | Tras G1.2, F2.1 |
| **DX.2** | Demo | 2 | Panel admin “Evolución” o “Aprendizaje aplicado”: listar reglas añadidas desde feedback y/o resumen (errores con corrección aplicada). Requiere endpoint o datos de learning-engine/gateway (reglas recientes o metadatos). | Admin ve que el aprendizaje se aplica (reglas, evolución). | Sí | — | Tras LE2.2, O2.3, F2.2 |
| **DX.3** | Demo | 2 | (Opcional) Learning-engine: al procesar 👎, guardar error signature (problem_signature, mistake, correction, learned) y exponer para admin (GET /admin/errors o nuevo endpoint incluye corrección aprendida). | Admin ve “error → corrección aprendida”. | Opcional | — | Tras LE2.1 o LE2.2 |

**Docs de referencia:** [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md), [ARCHITECTURE.md](ARCHITECTURE.md) §7.

---

## 4. Integración y pruebas

Tareas que **no son de un solo módulo**: validan flujos entre servicios y deben ejecutarse cuando los módulos implicados estén listos.

### 4.1 Tests integrados (IT) por flujo

| ID | Sem | Flujo | Módulos | Qué verificar |
|----|-----|--------|---------|----------------|
| **IT1.1** | 1 | Chat E2E | Frontend → Gateway → Orchestrator → LLM | POST /chat devuelve respuesta de modelo. |
| **IT1.2** | 1 | Memoria en chat | Orchestrator, Memory | Tras 2 turnos, el contexto incluye el primero; turno guardado en MongoDB. |
| **IT1.3** | 1 | Health | Gateway, Orchestrator | GET /health 200. |
| **IT2.1** | 2 | Feedback E2E | Frontend → Gateway → Orchestrator → Memory | POST /feedback persiste y es recuperable. |
| **IT2.2** | 2 | Prompt tuning | Learning Engine, Orchestrator | Regla añadida aparece en el siguiente prompt (log o test de integración). |
| **IT2.3** | 2 | Admin | Frontend, Gateway, Memory | GET /memory/history, GET /admin/stats y GET /admin/errors devuelven datos coherentes. |
| **IT2.4** | 2 | Stack completo | Deployment | docker-compose up; chat + feedback + admin funcionan. |

### 4.2 Tests unitarios (UT) por proyecto

Cada tarea marcada **UT** debe tener al menos un test en su módulo (o mock del siguiente eslabón). Los Implementers deben añadir/actualizar tests al implementar; el Documentation Agent puede revisar trazabilidad y cobertura.

| Proyecto | Alcance UT (demo) |
|----------|-------------------|
| frontend | Componentes Chat y Admin; cliente API (mock Gateway). |
| api-gateway | Controllers (mock Orchestrator/Memory); Health. |
| orchestrator | Endpoints con mock LLM y mock Memory. |
| memory-engine | Episódico (get/append); identidad (get); feedback. |
| learning-engine | Generación de ejemplos; reglas de prompt. |
| deployment | (Opcional) Scripts de health o smoke. |

### 4.3 Automatización

- **Por módulo:** `npm test` (frontend), `dotnet test` (api-gateway), `pytest` (orchestrator, memory-engine, learning-engine). Ver [CI-CD.md](../deployment/CI-CD.md).
- **Integración:** Tras `docker-compose up`, suite de tests E2E (Postman, Playwright o scripts curl) contra Gateway; puede vivir en `deployment/` o en un job de CI.

---

## 5. Dependencias entre tareas (orden para agentes)

Gráfico simplificado para no bloquear en paralelo:

- **Semana 1 (paralelo por proyecto):**  
  F1.1, F1.2 | G1.1, G1.2, G1.3 | O1.1 | L1.1 | M1.1, M1.2, M1.3 | D1.1  
  Luego: O1.2 (usa M1.1), D1.2 (usa imágenes).  
  Después: **IT1.1, IT1.2, IT1.3**.

- **Semana 2 (paralelo por proyecto):**  
  F2.1, F2.2, F2.3 | G2.1, G2.2, G2.3 | O2.1, O2.2, O2.3, O2.4 | LE2.1, LE2.2, LE2.3 | M2.1 | L2.1 | D2.1, D2.2  
  O2.1 depende de M1.2; O2.3 depende de LE2.2.  
  Después: **IT2.1, IT2.2, IT2.3, IT2.4**.  
  **Demo value:** Tras O2.3, F2.2: **DX.1** (acknowledgment) → **DX.2** (panel evolución) → **DX.3** (opcional, memoria del error).

---

## 6. Referencias

- [DEMO_FLOW_VALUE.md](DEMO_FLOW_VALUE.md) — **Flujo de demo:** 4 capas (UX, backend, cerebro, prueba), guion presentador, tareas DX.1–DX.3.
- [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) — **Arquitectura cerebral:** ciencia (cognición, memoria, identidad, consciencia, aprendizaje, evolución, metacognición) y mapeo a tareas.
- [BACKLOG.md](BACKLOG.md) — Epics y User Stories (visión producto).
- [AGENT_TASKS.md](AGENT_TASKS.md) — Desglose paso a paso por US (para Implementer).
- [AGENT_ROLES_AND_ONBOARDING.md](AGENT_ROLES_AND_ONBOARDING.md) — Roles (Implementer, JPO, Documentation Agent) y contexto por rol.
- [CRONOGRAMA_DEMO.md](CRONOGRAMA_DEMO.md) — Timeline 2 semanas.
- [DEMO_PATH.md](DEMO_PATH.md) — Pasos pragmáticos y prompts Cursor.
- [JPO_PROJECT_RATIONALE.md](JPO_PROJECT_RATIONALE.md) — Objetivos y criterios de progreso (JPO).
