# Plantillas de uso (anexo v1.1)

Ejemplos prácticos para invocar las siete Skills y recomendaciones orientativas de modelo. Es un **anexo operativo**, no metodología canónica.

## Regla de oro

La fuente metodológica única sigue siendo `skills/<skill>/SKILL.md`. Los prompts de `prompts/` son ejemplos de **invocación**: indican qué Skill usar, sobre qué repositorio y con qué contexto, pero no repiten sus reglas. Si cambia un núcleo, se revisa su prompt de ejemplo; no al revés.

Las Skills se invocan explícitamente (`disable-model-invocation: true`). Para usarlas, el adaptador OpenCode debe estar instalado en `.opencode/skills/<skill>/SKILL.md` del consumidor (ver `setup.ps1` / `setup.sh`).

## Contenido

- `prompts/project-init.md`, `backlog.md`, `story.md`, `pair.md`, `brain.md`, `review.md`, `release.md`: un ejemplo de invocación por Skill, con la salida esperada y el nivel de modelo sugerido.
- `models.md`: niveles de modelo, recomendación por Skill y reglas de uso.

## Mantenimiento

`python scripts/validate.py` comprueba que existen los siete prompts y que `models.md` menciona las siete Skills. Las plantillas ADR, `story-plan`, `review-report` y `session-handoff` que se describen en `METHODOLOGY.md` siguen fuera del alcance de esta v1.1.
