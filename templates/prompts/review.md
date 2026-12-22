# Ejemplo de invocación: Review

> Anexo v1.1. Las reglas completas están en `skills/review/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill review sobre <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/review/SKILL.md del repositorio canónico.
Alcance: <BASE_Y_PUNTA_O_CAMBIOS_LOCALES>.
Exclusiones acordadas: <EXCLUSIONES>.
Criterios y receta del proyecto: <CRITERIOS_Y_RECETA_O_REFERENCIA>.
Evidencia previa si existe: <REFERENCIA>.
Entrega el informe usando templates/review-report.md del repositorio canónico.
```

## Salida esperada

Informe de revisión con alcance, resultados vinculados a los criterios y hallazgos.

## Modelo sugerido

**R** para la revisión asistida, más las herramientas deterministas locales (tests, linter, análisis estático), que no se sustituyen por IA. Ver `templates/models.md`.
