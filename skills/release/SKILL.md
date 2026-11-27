# Skill Release — Núcleo portable

## Responsabilidad
Controlar la integración y entrega de cambios: comprobar los criterios de aceptación, las evidencias de Review, las protecciones del repositorio y la aprobación humana antes de reportar una entrega como lista.

## Entrada
Ruta al repositorio objetivo y, opcionalmente, la fuente de los criterios de aceptación y la ubicación de las evidencias de Review. Por defecto se consideran los cambios pendientes respecto a `HEAD`.

## Salida
Un informe de entrega en Markdown que registra:
- Los cambios pendientes y la fuente aplicable de sus criterios de aceptación.
- La correspondencia entre las evidencias de Review y los cambios que se pretenden entregar.
- Las protecciones verificables localmente y, las remotas, como «no verificado».
- Si la aprobación humana explícita se solicitó, concedió o denegó.
- Si la entrega queda lista o bloqueada, con motivos y rutas de archivos concretas.
- Si no hay cambios pendientes, se informa sin generar una entrega vacía.

## Relación con Review y Brain
- **Requires: #11 (Review)**. Release depende de los resultados de Review antes de reportar una entrega como lista.
- Si `.ai/BRAIN.md` existe, puede consultarse como contexto adicional, pero no es requisito.

## Límites estrictos
Release es únicamente una capacidad de **preparación y control**:
- No hace commits, push ni merges.
- No modifica protecciones del repositorio.
- No despliega en producción ni entornos remotos.
- No soluciona cambios bloqueados; solo los reporta.
- El informe de entrega es informativo: no bloquea commits ni integraciones por sí mismo.

## Alcance de los cambios y fuente de criterios
1. Identificar cambios pendientes respecto a `HEAD`: modificados, añadidos (incluidos no rastreados) y eliminados; diferenciando preparados (staged) y no preparados (unstaged).
2. Identificar la fuente aplicable de los criterios de aceptación de esos cambios (plan del cambio, backlog o documentación del experimento).
3. Si no puede identificarse la fuente, reportarlo y bloquear la entrega.

## Correspondencia con las evidencias de Review
1. Localizar las evidencias de Review disponibles para el repositorio objetivo.
2. Comprobar que corresponden **exactamente** a los cambios que se pretenden entregar: mismas rutas de archivo y mismas versiones.
3. Si las evidencias están ausentes, son anteriores a los cambios o describen un conjunto distinto, bloquear la entrega y reportar la discrepancia con rutas concretas.

## Protecciones y CI
1. Revisar las protecciones **verificables localmente**: archivos de configuración del repositorio, ramas locales y configuración de `git`.
2. Indicar expresamente como **«no verificado»** cualquier protección remota que no pueda comprobarse localmente.
3. No asumir que una protección remota existe solo porque exista una local equivalente.
4. Documentar qué procesos de CI locales aplican; no omitir ninguna verificación disponible.

## Aprobación humana explícita
1. Solicitar la aprobación **durante la ejecución de Release**, antes de reportar la entrega como lista.
2. Nunca inferirla del silencio, de instrucciones anteriores ni de la ausencia de objeciones.
3. Registrar en el informe si se concedió o se denegó; sin aprobación explícita no se avanza.

## Bloqueo de cambios no verificados
- Si un cambio no pasa las verificaciones de Review o tests, no se reporta como entregable.
- Si faltan criterios, no hay correspondencia con Review, falta aprobación o hay verificaciones fallidas, la entrega se reporta como **bloqueada**, indicando el motivo y las rutas de archivos implicadas.
- No se intenta corregir ni solucionar el bloqueo desde Release.

## Reglas de salida
- Generar únicamente un informe de entrega en Markdown.
- No modificar código de aplicación, documentación existente ni configuración del repositorio.
- No instalar herramientas nuevas.
- No bloquear commits ni integraciones por sí mismo; el informe es informativo.

## Secciones previstas del informe
1. Resumen ejecutivo (estado de la entrega, cambios inspeccionados).
2. Cambios pendientes respecto a HEAD y fuente de criterios de aceptación.
3. Correspondencia con evidencias de Review (rutas y versiones).
4. Protecciones y CI: verificables localmente vs. remotas «no verificado».
5. Aprobación humana explícita (solicitada / concedida / denegada).
6. Estado de la entrega (lista o bloqueada) y hallazgos con rutas concretas.
7. Conclusión y próximos pasos sugeridos.
