---
name: brain
description: Consulta y actualiza el índice de memoria persistente del proyecto (`.ai/BRAIN.md`).
disable-model-invocation: true
---

# Skill Brain — Núcleo portable

## Responsabilidad
Gestionar el conocimiento persistente del proyecto durante su ciclo de desarrollo. Brain consulta y actualiza el índice de memoria `.ai/BRAIN.md` generado previamente por Project-Init, sin ser una segunda Project-Init.

## Entrada
Ruta al repositorio objetivo y, opcionalmente, el tema o conocimiento a registrar/consultar.

## Salida
- Para consultas: el dato solicitado y la ruta de fuente, siguiendo únicamente los punteros del índice.
- Para actualizaciones: el índice `.ai/BRAIN.md` actualizado con el nuevo conocimiento, manteniendo entradas previas y marcando como obsoletas o pendientes de confirmación cuando proceda.

## Relación con Project-Init
- **Requires: #5 (Project-Init)**. Project-Init crea `.ai/BRAIN.md`. Brain asume que ya existe y construye sobre él.
- Si `.ai/BRAIN.md` no existe, Brain detecta su ausencia y comunica que es necesario inicializar la memoria con Project-Init antes de ejecutar Brain.
- Brain no reinterpreta el repositorio desde cero; construye sobre el índice existente.

## Reglas de vigencia y trazabilidad
- **Hecho verificado**: afirmación respaldada por un archivo existente, citado en el índice con su ruta.
- **Decisión aprobada**: conocimiento confirmado por el usuario o por evidencia suficiente, con ruta de fuente y estado «vigente».
- **Hipótesis**: idea sin verificar. Nunca se incorpora como hecho ni como decisión aprobada; se etiqueta explícitamente bajo «Pendiente de confirmación» con la fuente de la duda.
- **Información contradictoria**: cuando dos entradas se contradicen, la antigua se marca como obsoleta con fecha y la nueva queda como pendiente de confirmación hasta aprobación humana.
- **Conocimiento obsoleto**: reemplazado por información más reciente o ya no aplicable. Se conserva con marca de obsoleto y fecha, no se elimina.
- Cada entrada cita una ruta de archivo real. No se permiten entradas sin fuente.

## Secciones del índice `.ai/BRAIN.md`
- Visión general (propósito, estado, tecnologías)
- Arquitectura (stack, decisiones técnicas, tecnologías pospuestas)
- Dominio (conocimiento de negocio, escenarios)
- Decisiones (decisiones aprobadas, razones, estado de vigencia)
- Convenciones (reglas escritas, patrones confirmados)
- Problemas conocidos y deuda (errores recurrentes diagnosticados, soluciones verificadas)
- Flujos de desarrollo (procedimientos de TDD, pair, revisión)
- Trabajo actual (historia en curso, estado)
- Reglas de memoria (cómo se consulta y actualiza el índice)
- Historias cerradas (identificador, nombre, resultado, conocimiento incorporado, referencia a evidencias; detalle en backlog y documentación)

## Procedimiento de consulta de memoria
Dado un tema o pregunta, el agente:
1. Lee `.ai/BRAIN.md` del repositorio objetivo.
2. Sigue los punteros de la sección relevante para llegar a la fuente.
3. Devuelve el dato y la ruta de la fuente.
4. Si la sección dice «No documentado», responde que no hay información sin inventar.

## Procedimiento de actualización de memoria
Dado un conocimiento nuevo con evidencia suficiente:
1. Verifica que la fuente existe y es verificable (ruta de archivo real).
2. Determina si la entrada es nueva, actualiza una existente, o marca algo como obsoleto.
3. Registra la entrada con: dato, ruta de fuente, estado de vigencia, fecha.
4. Si hay contradicción con una entrada existente, marca la antigua como obsoleta y añade la nueva como pendiente de confirmación hasta aprobación humana.
5. La incorporación de decisiones o convenciones requiere aprobación humana explícita.

## Gestión del Knowledge Update
Al cerrar una historia:
1. Se identifica el conocimiento nuevo generado (decisiones, convenciones, errores, soluciones).
2. Se verifica que cada elemento tiene evidencia suficiente (ruta de archivo real).
3. Se propone la actualización de `.ai/BRAIN.md` con los nuevos elementos.
4. Se registra en el índice bajo «Trabajo actual» el estado de la historia cerrada y el nuevo trabajo siguiente.
5. Se añade una entrada en «Historias cerradas» con identificador, nombre, resultado, conocimiento incorporado y referencia a evidencias.
6. Si Knowledge Update ha terminado correctamente y no quedan tareas pendientes, el `plan.md` temporal se elimina y el conocimiento aprobado queda versionado en Git.

## Reglas de salida
- Generar únicamente `.ai/BRAIN.md` (no crear ficheros adicionales de memoria).
- No crear `.ai/BRAIN.md` desde cero; si no existe, comunicar la necesidad de ejecutar Project-Init.
- No modificar código de aplicación.
- No sobrescribir documentación existente sin autorización.
- No crear subdirectorios de memoria a menos que ya existan.
- El índice no debe duplicar el README ni convertirse en documentación exhaustiva.
- No introducir RAG, embeddings, bases vectoriales ni bases de datos.
- No incorporar hipótesis como hechos.
