# Ejemplo de invocación: Story

> Anexo v1.1. Las reglas completas están en `skills/story/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill story para refinar UNA historia de backlog.md:
<PEGA_LA_HISTORIA_AQUÍ>

Sigue las reglas de skills/story/SKILL.md del repositorio canónico.
Genera preguntas y suposiciones, criterios de aceptación en Given/When/Then,
Out of Scope y un plan mínimo de pruebas e implementación.
Si la historia contradice una decisión vigente, señálalo antes de continuar.
No escribas plan.md hasta que apruebe el resultado.
```

## Salida esperada

Un `plan.md` temporal, aprobado por ti, con criterios verificables y alcance explícitamente acotado.

## Modelo sugerido

**R** (alto razonamiento): hay que eliminar ambigüedades sin adelantarse a la implementación. Ver `templates/models.md`.
