# Skill Review — Núcleo portable

## Responsabilidad
Ejecutar verificaciones deterministas y revisión asistida por IA sobre cambios propuestos en un repositorio, generando un informe de hallazgos con evidencias vinculadas a rutas de archivos concretas.

## Entrada
Ruta al repositorio objetivo, criterios acordados con su revisión, receta del proyecto o referencia y alcance. El alcance puede ser un intervalo Git, cambios locales o ambos. Si no se indica, revisar los cambios pendientes respecto a HEAD.

## Salida
Un informe de revisión en Markdown según `templates/review-report.md` del canónico que distingue:
- Resultados de los controles vinculados al criterio, al alcance probado y a su evidencia.
- Valoraciones del agente (recomendaciones, observaciones, riesgos potenciales).
- Qué archivos y diferencias se inspeccionaron realmente.
- Si el alcance acordado carece de cambios, informar de ello sin generar un informe vacío.

## Relación con Project-Init y Brain
- **Independiente de Project-Init y Brain**. No requiere `.ai/BRAIN.md` para ejecutarse.
- Si `.ai/BRAIN.md` existe, puede consultarse como contexto adicional (convenciones, decisiones, problemas conocidos), pero no es requisito.

## Verificaciones
1. Consultar la receta acordada y comprobar los requisitos disponibles antes de ejecutar. Usar los controles existentes y autorizados del proyecto. No instalar herramientas ni dependencias nuevas. Si falta una dependencia, registrar el bloqueo sin modificar el entorno. Si falta la receta o la expectativa, dejar el criterio pendiente y explicar qué falta.
2. Separar el estado de ejecución del dictamen del control. Marcar **No ejecutado** si se omite una comprobación o queda sin ejecutar por un bloqueo y registrar el motivo. Si el control sigue siendo pertinente y carece de evidencia válida, el criterio queda pendiente.
3. Aplicar los estados al control según la evidencia:
   - **Superado** cuando una comprobación pertinente satisface el resultado esperado. La ausencia de diagnósticos puede acreditar un control si su contrato la define como éxito y la operación se ejecutó sobre el alcance acordado, como una comprobación de formato.
   - **Fallido** cuando una comprobación válida contradice el resultado esperado.
   - **Pendiente** cuando falta evidencia válida. Una ejecución con cero casos pertinentes sigue pendiente aunque devuelva código 0. También queda pendiente un resultado sin confirmar o invalidado por un fallo de infraestructura.
   - **No aplicable** cuando el control queda fuera del alcance, con justificación aceptada por la persona responsable.
4. Para una comprobación manual, registrar quién confirma, qué observó y en qué contexto, junto con la procedencia. La confirmación solo acredita ese control.
5. Si la conclusión depende de un dato de integridad, consignar el valor registrado o una referencia consultable que permita comprobarlo.
6. Reutilizar evidencia previa si conserva su pertinencia para el contenido relevante, la revisión del criterio y el control evaluado, incluida la receta, el entorno y las dependencias pertinentes. Registrar la procedencia y el motivo. Si cambia un dato del que depende el resultado o hay dudas, dejar el control pendiente hasta comprobarlo de nuevo.
7. Si cambia el verificador, el filtro, la receta o el mecanismo de comprobación, revisar la diferencia y contrastar la cobertura con una fuente independiente del mecanismo modificado. Una ejecución satisfactoria solo acredita el control si el contraste confirma la cobertura exigida. Si falta evidencia suficiente, dejar el control pendiente.
8. Dar por superado un criterio solo cuando la evidencia acredite los resultados esperados de todas sus comprobaciones obligatorias aplicables. Con cobertura parcial, indicar qué controles faltan y mantener el criterio sin acreditar.

## Alcance de los cambios
- Para un intervalo Git, fijar base y punta con identificadores de revisión y examinar su diferencia, aunque el árbol de trabajo esté limpio.
- Para cambios locales, distinguir índice, árbol de trabajo y archivos sin seguimiento respecto a la revisión de partida. El informe es provisional y debe identificar el contenido efectivamente revisado con una referencia que lo distinga de otros estados con el mismo HEAD, como el diff revisado y, si corresponde, la identificación del contenido sin seguimiento incluido.
- Registrar los archivos y diferencias inspeccionados y declarar las exclusiones. Identificar por separado el objetivo probado si difiere del revisado y dejar pendiente el control si la evidencia no cubre el objetivo revisado.

## Revisión asistida por IA
- Evaluar arquitectura, mantenibilidad, criterios de aceptación, vulnerabilidades y carencias de pruebas.
- Diferenciar hechos verificables, riesgos potenciales y recomendaciones.
- No presentar la revisión de seguridad como un análisis exhaustivo ni garantizar la ausencia de vulnerabilidades.

## Solo lectura
- Review puede inspeccionar archivos, ejecutar verificaciones y generar informes.
- No puede modificar el código revisado ni intentar solucionar los hallazgos.

## Reglas de salida
- Generar únicamente un informe de revisión en Markdown.
- No modificar código de aplicación.
- No sobrescribir documentación existente sin autorización.
- No bloquear commits ni integraciones; el informe es informativo.

## Secciones previstas del informe
1. Resumen ejecutivo (estado general, cambios inspectados, herramientas verificadas).
2. Alcance y cambios identificados.
3. Verificaciones, estados y evidencias.
4. Revisión asistida por IA (hechos verificables, riesgos potenciales, recomendaciones; arquitectura, mantenibilidad, criterios de aceptación, vulnerabilidades, carencias de pruebas).
5. Hallazgos con evidencias vinculadas a rutas de archivos concretas.
6. Conclusión y próximos pasos sugeridos.
