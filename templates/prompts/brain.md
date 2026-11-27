# Ejemplo de invocación: Brain

> Anexo v1.1. Las reglas completas están en `skills/brain/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo (consulta)

```text
Usa la skill brain sobre <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/brain/SKILL.md del repositorio canónico.
Consulta en .ai/BRAIN.md qué decisiones están vigentes sobre <TEMA>
y devuélveme el dato con la ruta de su fuente. Si dice «No documentado»,
dilo sin inventar nada.
```

## Prompt de ejemplo (Knowledge Update al cerrar una historia)

```text
Usa la skill brain para ejecutar el Knowledge Update de la historia <ID>.
Sigue las reglas de skills/brain/SKILL.md del repositorio canónico.
Contrasta las evidencias, añade la entrada en «Historias cerradas», marca
como obsoletas con fecha las entradas contradichas y pide mi aprobación
antes de incorporar decisiones o convenciones. Si no quedan tareas pendientes,
elimina plan.md.
```

## Salida esperada

Respuestas con ruta de fuente, o `.ai/BRAIN.md` actualizado, sin hipótesis convertidas en hechos.

## Modelo sugerido

**R** (alto razonamiento): conservar trazabilidad y detectar contradicciones. Ver `templates/models.md`.
