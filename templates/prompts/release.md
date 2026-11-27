# Ejemplo de invocación: Release

> Anexo v1.1. Las reglas completas están en `skills/release/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill release sobre <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/release/SKILL.md del repositorio canónico.
Comprueba los cambios pendientes respecto a HEAD, su fuente de criterios y
la correspondencia exacta con las evidencias de review. Verifica solo las
protecciones locales; marca las remotas como «no verificado».
Pídime la aprobación explícita antes de reportar la entrega como lista y
genera el informe de entrega. No hagas commits, push, merges ni despliegues.
```

## Salida esperada

Informe de entrega que declara la entrega «lista» o «bloqueada» con motivos y rutas concretas. Nunca ejecuta la integración.

## Modelo sugerido

**E** (económico): es control formal, no creatividad. La aprobación la das tú, no la infiere el modelo. Ver `templates/models.md`.
