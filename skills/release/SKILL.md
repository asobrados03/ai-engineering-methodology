# Skill Release — Núcleo portable

## Responsabilidad
Controlar la integración y entrega de cambios: comprobar los criterios de aceptación, las evidencias de Review, las protecciones del repositorio y la aprobación humana antes de reportar una entrega como lista.

## Entrada
Repositorio, objetivo de entrega, fuente y revisión de los criterios vigentes, informe de Review y receta o referencia a los controles del proyecto.

## Salida
Un informe de entrega en Markdown que registra:
- Los cambios pendientes y la fuente aplicable de sus criterios de aceptación.
- La correspondencia entre las evidencias de Review y los cambios que se pretenden entregar.
- Los controles y protecciones aplicables, su estado y el momento en que se exigen.
- Las decisiones humanas sobre preparación e integración y las excepciones justificadas.
- El dictamen, su motivo, las rutas afectadas cuando proceda y el siguiente paso.
- Si no hay cambios pendientes, se informa sin generar una entrega vacía.

## Relación con Review y Brain
- **Requires: Review**. Release depende de los resultados de Review antes de reportar una entrega como lista.
- Si `.ai/BRAIN.md` existe, puede consultarse como contexto adicional, pero no es requisito.

## Límites estrictos
Release emite un dictamen informativo. La autorización para preparar una solicitud permite su preparación documental. Tanto el dictamen como las decisiones humanas registradas por Release carecen de efectos sobre los permisos técnicos.
- No hace commits, push ni merges.
- No abre solicitudes, ejecuta CI remota ni realiza otras operaciones de escritura en Git o plataformas remotas.
- No modifica protecciones del repositorio.
- No despliega en producción ni entornos remotos.
- No soluciona cambios bloqueados; solo los reporta.
- El informe de entrega es informativo: no bloquea commits ni integraciones por sí mismo.

## Alcance de los cambios y fuente de criterios
1. Identificar el objetivo exacto y los criterios vigentes, incluida la revisión del acuerdo. Aplicar las reglas de alcance de Review. Un intervalo confirmado se identifica por base y punta, también con árbol limpio.
2. Si el objetivo incluye cambios locales, identificar el contenido provisional según Review. Declarar las exclusiones, incluidos los cambios locales ajenos a un intervalo confirmado.
3. Si el objetivo o los criterios vigentes quedan sin identificar, bloquear el avance y registrar qué falta. Si el alcance identificado carece de cambios, informar de ello sin generar una entrega vacía.

## Correspondencia con las evidencias de Review
1. Usar el [contrato de Review](../review/SKILL.md) y su [informe](../../templates/review-report.md) como fuente de alcance, estados y reglas de reutilización.
2. Contrastar el objetivo de entrega con el revisado y el probado, y los criterios vigentes con los acreditados. Comprobar las diferencias posteriores y su efecto por control. Las rutas por sí solas son insuficientes para acreditar correspondencia.
3. Reutilizar únicamente la evidencia que siga vigente según Review. Registrar su procedencia y el motivo. Dejar pendiente el control afectado si falta evidencia válida o la correspondencia sigue en duda. Registrar la discrepancia y el control que requiere nueva verificación.

## Protecciones y CI
1. Identificar con la receta y las protecciones del proyecto qué controles son obligatorios antes de preparar la solicitud y cuáles se exigen para integrar. Si no se puede determinar si un control es previo, dejar ese requisito sin acreditar.
2. Consultar evidencia disponible en modo de solo lectura. Vincular cada resultado de CI al objetivo vigente. Un resultado de otra punta presentado para acreditar un control es evidencia inválida si su correspondencia no está demostrada según Review. Registrar como **«no verificado»** el estado remoto desconocido. Una configuración local por sí sola resulta insuficiente para acreditar una protección remota.

## Aprobación humana explícita
1. Solicitar durante Release dos decisiones distintas cuando correspondan. Pedir autorización para preparar la solicitud una vez satisfechos sus requisitos previos. Pedir la aprobación definitiva para integrar una vez acreditados todos los controles obligatorios del objetivo fijo. La preparación puede preceder a la CI que se activa al abrir la solicitud.
2. Vincular cada decisión a su finalidad, al objetivo exacto y a la fuente y revisión de los criterios vigentes. Registrar quién decide, el estado de la decisión y su referencia. Invalidar la decisión si cambia el objetivo o los criterios y solicitarla de nuevo cuando proceda.
3. Exigir una decisión explícita para cada paso. El silencio, las decisiones de otras fases y las confirmaciones de pruebas manuales carecen de efecto como aprobación de Release. La autorización de preparación tampoco acredita la decisión de integrar.
4. Registrar las excepciones aceptadas por la persona competente con motivo, alcance, objetivo, revisión de criterios y referencia. Aplicar el estado «No aplicable» según Review cuando corresponda. Toda excepción respeta los controles obligatorios aplicables y conserva sus resultados, incluidos los fallos.

## Dictamen
Aplicar estas condiciones en orden.

1. **Avance bloqueado** ante un fallo obligatorio vigente, un requisito previo sin acreditar o evidencia inválida presentada para acreditar un control. Indicar qué impide avanzar. La evidencia histórica citada solo como contexto queda fuera de esta decisión.
2. **Apto para integrar** si el objetivo es fijo, todos los controles obligatorios aplicables están acreditados con evidencia vigente y existe aprobación definitiva vinculada. Una CI obligatoria pendiente o desconocida y cualquier protección remota obligatoria sin acreditar impiden este dictamen.
3. **Solicitud de integración preparable, con integración pendiente** si existe autorización vigente para prepararla y solo faltan requisitos de integración. La CI obligatoria que se activa tras abrir la solicitud, los estados remotos exigidos para integrar y la aprobación definitiva pueden seguir pendientes. Registrar lo que falta para integrar.
4. **Avance bloqueado** en los demás casos. Indicar la decisión humana o el requisito que falta para el paso evaluado.

## Reglas de salida
- Generar únicamente un informe de entrega en Markdown.
- No modificar código de aplicación, documentación existente ni configuración del repositorio.
- No instalar herramientas nuevas.
- No bloquear commits ni integraciones por sí mismo; el informe es informativo.

## Secciones previstas del informe
1. Resumen ejecutivo (estado de la entrega, cambios inspeccionados).
2. Objetivo de entrega, exclusiones y fuente y revisión de los criterios.
3. Objetivos revisado y probado, vigencia de las evidencias por control, procedencia y discrepancias.
4. Protecciones y CI, con obligatoriedad, momento de exigencia, objetivo acreditado y estado local o remoto.
5. Autorización de preparación, aprobación definitiva y excepciones, con sus referencias y vigencia.
6. Dictamen, controles pendientes y hallazgos con rutas concretas.
7. Conclusión y próximos pasos sugeridos.
