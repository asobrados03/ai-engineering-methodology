# Ejemplo de invocación: Review

> Anexo v1.1. Las reglas completas están en `skills/review/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill review sobre <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/review/SKILL.md del repositorio canónico.
Revisa los cambios pendientes respecto a HEAD: ejecuta solo las verificaciones
deterministas disponibles en el repositorio, marca como «no ejecutado» lo que
falte y genera un informe en Markdown con hallazgos vinculados a rutas concretas.
No modifiques código ni intentes corregir los hallazgos.
```

## Salida esperada

Informe de revisión con evidencias, incidencias y recomendaciones; solo lectura.

## Modelo sugerido

**R** para la revisión asistida, más las herramientas deterministas locales (tests, linter, análisis estático), que no se sustituyen por IA. Ver `templates/models.md`.
