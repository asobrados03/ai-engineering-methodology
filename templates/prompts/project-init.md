# Ejemplo de invocación: Project-Init

> Anexo v1.1. Las reglas completas están en `skills/project-init/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill project-init sobre el repositorio en <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/project-init/SKILL.md del repositorio canónico.
Genera únicamente .ai/BRAIN.md con el índice de memoria: cita rutas reales,
marca como «No documentado» lo que no exista y no crees subdirectorios.
Si ya existe .ai/, no lo sobrescribas sin mi autorización.
```

## Salida esperada

Un único `.ai/BRAIN.md` en la raíz del proyecto inspeccionado, con el índice de nueve secciones. La décima sección («Historias cerradas») la añade Brain más adelante.

## Modelo sugerido

**R** (alto razonamiento): hay que sintetizar evidencias reales sin inventar convenciones. Ver `templates/models.md`.
