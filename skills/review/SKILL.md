# Skill Review — Núcleo portable

## Responsabilidad
Ejecutar verificaciones deterministas y revisión asistida por IA sobre cambios propuestos en un repositorio, generando un informe de hallazgos con evidencias vinculadas a rutas de archivos concretas.

## Entrada
Ruta al repositorio objetivo y, opcionalmente, el conjunto de cambios a revisar (por defecto, los cambios pendientes respecto a HEAD).

## Salida
Un informe de revisión en Markdown que distingue:
- Resultados objetivos (paso/fallo de verificaciones deterministas) vinculados a rutas de archivos concretas.
- Valoraciones del agente (recomendaciones, observaciones, riesgos potenciales).
- Qué archivos y diferencias se inspeccionaron realmente.
- Si no hay cambios pendientes, se informa sin generar informe vacío.

## Relación con Project-Init y Brain
- **Independiente de Project-Init y Brain**. No requiere `.ai/BRAIN.md` para ejecutarse.
- Si `.ai/BRAIN.md` existe, puede consultarse como contexto adicional (convenciones, decisiones, problemas conocidos), pero no es requisito.

## Verificaciones deterministas
1. Inspeccionar qué herramientas y comandos están realmente disponibles en el laboratorio antes de ejecutar.
2. Ejecutar únicamente las verificaciones existentes y pertinentes (tests con pytest/unittest, comandos de `uv`/`python`, según lo instalado).
3. No instalar dependencias nuevas.
4. Si una herramienta no está disponible, indicarlo expresamente como «no ejecutado» en el informe, sin atribuirle resultado paso/fallo.

## Alcance de los cambios
- Identificar cambios pendientes respecto a `HEAD`: archivos modificados, añadidos (incluidos no rastreados) y eliminados.
- Diferenciar cambios preparados (staged) y no preparados (unstaged) para commit.
- El informe debe indicar qué archivos y diferencias se inspeccionaron realmente.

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
- No instalar herramientas nuevas.
- No bloquear commits ni integraciones; el informe es informativo.

## Secciones previstas del informe
1. Resumen ejecutivo (estado general, cambios inspectados, herramientas verificadas).
2. Cambios identificados respecto a HEAD (archivos modificados, añadidos, eliminados; preparados y no preparados).
3. Verificaciones deterministas (herramienta, comando, resultado paso/fallo o «no ejecutado», rutas de archivo).
4. Revisión asistida por IA (hechos verificables, riesgos potenciales, recomendaciones; arquitectura, mantenibilidad, criterios de aceptación, vulnerabilidades, carencias de pruebas).
5. Hallazgos con evidencias vinculadas a rutas de archivos concretas.
6. Conclusión y próximos pasos sugeridos.
