# Ejemplo de invocación: Backlog

> Anexo v1.1. Las reglas completas están en `skills/backlog/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill backlog para dividir esta idea en un MVP:
<DESCRIBE_TU_IDEA>

Sigue las reglas de skills/backlog/SKILL.md del repositorio canónico.
Antes de proponer el backlog, hazme las preguntas aclaratorias necesarias
y pregúntame por restricciones que cambien la arquitectura desde el inicio.
No incluyas criterios de aceptación, estimaciones ni detalles técnicos.
Cuando lo apruebe, guárdalo en backlog.md.
```

## Salida esperada

`backlog.md` con historias de una línea, atómicas y end-to-end, en formato «Como…, quiero…, para…». Sin criterios ni implementación.

## Modelo sugerido

**R** (alto razonamiento): requiere criterio de producto para mantener el MVP pequeño. Ver `templates/models.md`.
