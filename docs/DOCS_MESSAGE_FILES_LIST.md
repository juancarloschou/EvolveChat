# docs/ — Ficheros tipo "mensaje de un rol a otro" (enumeración)

Lista para revisar si se pueden borrar una vez leídos por los destinatarios. Clasificación: **Mantener** (documento vivo/formal) | **Se pueden borrar** (mensaje puntual, contenido ya está en otro sitio) | **Opcional** (plantilla o referencia; borrar solo si no se van a reutilizar).

---

## Enumeración

| # | Fichero | De → A | Tipo | Recomendación |
|---|---------|--------|------|----------------|
| 1 | **ARCHITECT_TO_JPO_MESSAGE.md** | ARQ → JPO | Documento formal recurrente (entregable del Architect) | **Mantener.** Se actualiza con cada revisión (estado, §8 Option C, deuda, próximos pasos). Referenciado en ARCHITECT_ROLE, TEAM_TASKS_CURRENT, AGENT_ROLES_AND_ONBOARDING, docs/README, DEMO_SCRIPT_MESSAGES, IMPLEMENTER_ASSIGNMENTS. |
| 2 | **ARCHITECT_INDICACIONES_IMPLEMENTER.md** | ARQ → Implementer | Revisión e indicaciones tras entregas | **Mantener.** Entregable formal del Architect; se usa tras cada batch (O2.1/O2.2, LoRA pause, §6 demo value). Referenciado en ARCHITECT_ROLE, docs/README, ROADMAP_DEMO, TEAM_CONTEXT, QA_AND_TEST_PLAN. |
| 3 | **JPO_MESSAGE_IMPLEMENTER_QA_AFTER_ARQ.md** | JPO → Implementer y QA | Mensaje puntual (6 Feb 2026, tras reporte ARQ) | **Se pueden borrar.** Contenido (DX.1–DX.3, orden, “no empezar hasta asignar”) está en IMPLEMENTER_ASSIGNMENTS §2 y TEAM_TASKS. **Referencias a actualizar si se borra:** TEAM_TASKS_CURRENT (§3), QA_AND_TEST_PLAN (2 refs), JPO_PROJECT_RATIONALE, DOCUMENTATION_AGENT_SELF_REVIEW, IMPLEMENTER_ASSIGNMENTS (1 ref) → apuntar a IMPLEMENTER_ASSIGNMENTS o quitar el enlace. |
| 4 | **JPO_MESSAGE_DOC_QA_RECEPTION.md** | Doc/QA → JPO | Mensaje puntual (recepción + snapshot QA/ética/marketing) | **Se pueden borrar.** Estado y próximos pasos están desfasados (O2.1/O2.2, G2.3+F2.2…). El “informe único” y redirecciones están en PROJECT_STATUS_REPORT y docs/README. **Referencias:** docs/README.md lo lista; se puede quitar la entrada. |
| 5 | **JPO_ORDERS_IMPLEMENTER_AND_DOCUMENTATION_AGENT.md** | JPO → Implementer y Doc Agent | Órdenes puntuales (6 Feb, O2.1+O2.2 y QA) | **Se pueden borrar.** Esa tanda está cerrada; las órdenes actuales viven en IMPLEMENTER_ASSIGNMENTS y TEAM_TASKS_CURRENT. **Referencias a actualizar:** docs/README, TEAM_TASKS_CURRENT (§3), QA_AND_TEST_PLAN (2 refs) → sustituir por IMPLEMENTER_ASSIGNMENTS §3 o TEAM_TASKS. |
| 6 | **IMPLEMENTER_REPORT_O24_TO_JPO.md** | Implementer → JPO | Reporte puntual (O2.4 Done, 6 Feb 2026) | **Se pueden borrar.** El resumen y la evaluación están en IMPLEMENTER_ASSIGNMENTS §2 (JPO evaluation O2.4, informes de entrega). No hay referencias cruzadas obligatorias. |
| 7 | **INDICACIONES_IMPLEMENTER_JPO_BRAIN_BACKLOG.md** | Indicaciones (Implementer + JPO) | Referencia: BRAIN + backlog, criterios, checklist | **Opcional.** No es un “mensaje ya leído”; es documento de instrucciones/contexto. Útil para tareas “cerebrales” futuras. docs/README lo enlaza. Borrar solo si se consolida en otro doc (p. ej. AGENT_TASKS o BACKLOG_DEMO_2_WEEKS). |
| 8 | **MESSAGE_QA_MARKETING_ETHICS_INDICATIONS.md** | Indicaciones QA / Marketing / Ética | Referencia: qué revisar y qué instrucciones seguir | **Mantener.** No es mensaje puntual; es referencia de coordinación (QA, marketing, ética). Citado en DOCUMENTATION_AGENT_ROLE. |
| 9 | **JPO_PROMPT_ARCHITECT_DEMO.md** | JPO (plantilla) → ARQ | Plantilla de prompt para asignar tarea al Architect | **Opcional.** Plantilla reutilizable. Borrar solo si no se va a volver a asignar esa tarea al ARQ; si se borra, no hay referencias críticas. |
| 10 | **JPO_PROMPT_DOC_AGENT_DEMO_QA.md** | JPO (plantilla) → Doc/QA | Plantilla de prompt para asignar demo/QA al Doc Agent | **Opcional.** Misma lógica que #9. |

---

## Resumen

- **Mantener (no borrar):** 1, 2, 8.  
- **Se pueden borrar** (mensajes puntuales ya reflejados en IMPLEMENTER_ASSIGNMENTS / TEAM_TASKS / PROJECT_STATUS_REPORT): 3, 4, 5, 6. Antes de borrar 3 y 5, actualizar las referencias indicadas arriba.  
- **Opcional** (borrar solo si se decide no reutilizar o consolidar): 7, 9, 10.

Si quieres, en un siguiente paso puedo proponer los cambios concretos en docs/README, TEAM_TASKS_CURRENT, QA_AND_TEST_PLAN, etc., para que puedas borrar 3, 4, 5 y 6 sin romper enlaces.
