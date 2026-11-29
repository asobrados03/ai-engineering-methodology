# ai-engineering-methodology

Repositorio canónico de la metodología *AI-Augmented Software Engineering* y de su biblioteca reutilizable de Skills.

## Propósito

Almacenar la fuente oficial de la metodología (`METHODOLOGY.md`), de las Skills metodológicas (Project-Init, Backlog, Story, Pair, Brain, Review y Release) y de sus adaptadores, para que puedan consumirse desde cualquier laboratorio o proyecto profesional sin mantener copias independientes del núcleo.

Este repositorio no es un laboratorio de experimentos: aquí vive solo la definición canónica, separada de sus adaptadores por herramienta.

## Estado real de la v1

- `METHODOLOGY.md`: metodología versión 1.2.0. Es la fuente canónica del documento; el fichero externo `Metodología AI-Augmented Software Engineering.md` queda como copia sincronizada.
- Núcleo portable y adaptador OpenCode disponibles para las siete Skills: `project-init`, `backlog`, `story`, `pair`, `brain`, `review` y `release`.
- `backlog`, `story` y `pair` se portaron el 2026-11-27 desde `agent-engineering-lab` sin modificar su contenido metodológico: se conserva el texto original en inglés y el cambio fue estructural (núcleo sin frontmatter + adaptador que delega).
- `templates/`: anexo operativo con ejemplos de invocación por Skill, modelos sugeridos por nivel de capacidad y plantillas operativas. No es metodología canónica: los prompts apuntan al núcleo.
- Publicación en GitHub: repositorio listo para publicar como versión 1.2.0. La validación en el laboratorio de referencia (`agent-engineering-lab`) se hará después de la publicación.

## Estructura real

```
ai-engineering-methodology/
├── README.md
├── LICENSE                       ← MIT
├── .gitignore
├── .github/workflows/validate.yml  ← check de CI en push y PR
├── METHODOLOGY.md
├── setup.ps1 / setup.sh          ← instalación de adaptadores en un consumidor
├── scripts/validate.py           ← coherencia núcleo/adaptador/plantillas
├── global-brain/                 ← memoria transversal del desarrollador
│   ├── BRAIN.md
│   ├── methodology.md
│   ├── engineering-principles.md
│   ├── preferences.md
│   └── lessons-learned.md
├── templates/                    ← anexo: prompts, modelos y plantillas operativas
│   ├── README.md
│   ├── models.md
│   ├── ADR.md
│   ├── story-plan.md
│   ├── review-report.md
│   ├── session-handoff.md
│   └── prompts/<skill>.md × 7
├── skills/                       ← núcleo portable, sin frontmatter de herramienta
│   ├── project-init/SKILL.md
│   ├── backlog/SKILL.md
│   ├── story/SKILL.md
│   ├── pair/SKILL.md
│   ├── brain/SKILL.md
│   ├── review/SKILL.md
│   └── release/SKILL.md
└── adapters/opencode/            ← frontmatter, invocación y delegación al núcleo
    ├── project-init/SKILL.md
    ├── backlog/SKILL.md
    ├── story/SKILL.md
    ├── pair/SKILL.md
    ├── brain/SKILL.md
    ├── review/SKILL.md
    └── release/SKILL.md
```

Las plantillas operativas (ADR, `story-plan`, `review-report`, `session-handoff`) están disponibles en `templates/` como anexo operativo. El `global-brain/` vive aquí como memoria transversal del desarrollador; cada proyecto consumidor tendrá su propio `.ai/BRAIN.md` (Project Brain).

## Puesta en marcha en un proyecto consumidor

Desde la raíz de este repositorio canónico, indicando el proyecto donde se van a usar las Skills:

```powershell
.\setup.ps1 -Target "C:\ruta\al\proyecto-consumidor"
```

En macOS/Linux:

```bash
./setup.sh /ruta/al/proyecto-consumidor
```

Los scripts copian los siete adaptadores a `.opencode/skills/<skill>/SKILL.md` del consumidor y sustituyen el placeholder `canonical_repo_path` por la ruta real de este repositorio. Los archivos existentes **no se sobrescriben**: usa `-Force` (PowerShell) o `FORCE=1` (bash) para reemplazarlos.

Procedimiento manual equivalente: copiar cada adaptador a `.opencode/skills/<skill>/SKILL.md` y sustituir `canonical_repo_path` y `<canonical_repo_path>` por la ruta local del repositorio canónico. No se usan enlaces simbólicos ni se guarda una copia del núcleo en el consumidor.

Después, invocar explícitamente `project-init` sobre el repositorio objetivo para generar su `.ai/BRAIN.md`. Las demás Skills se invocan también de forma explícita.

## Validación

Antes de publicar o tras modificar una Skill, comprobar que los siete núcleos y sus adaptadores siguen siendo coherentes:

```bash
python scripts/validate.py
```

La comprobación verifica que existe cada par núcleo/adaptador, que el núcleo no tiene frontmatter, que el adaptador declara `name`, `description` y `disable-model-invocation: true`, y que delega en `<canonical_repo_path>/skills/<skill>/SKILL.md`. Devuelve código de salida 1 si encuentra algún problema.

El workflow `.github/workflows/validate.yml` ejecuta esa comprobación en cada push y pull request y, además, prueba `setup.sh` en Ubuntu: instala los siete adaptadores en un consumidor temporal y verifica que no quede ningún placeholder sin resolver. Así se valida también la rama Linux, que no se puede probar desde Windows. El validador también comprueba que exista un prompt por Skill que apunte a su núcleo y que `templates/models.md` mencione las siete Skills.

## Plantillas y modelos sugeridos

`templates/README.md` explica el anexo, `templates/models.md` propone tres niveles de modelo (**R** alto razonamiento, **F** iteración rápida, **E** económico/determinista) con ejemplos de familia fechados y orientativos, y `templates/prompts/<skill>.md` contiene un ejemplo de invocación, la salida esperada y el nivel sugerido para cada Skill.

Además, `templates/` incluye las plantillas operativas de la metodología:

- `ADR.md` — registro de decisiones de arquitectura
- `story-plan.md` — plan temporal de una historia (salida de `story`)
- `review-report.md` — informe de revisión (salida de `review`)
- `session-handoff.md` — contexto para recuperar el trabajo en la siguiente sesión

Dos reglas: los prompts no repiten las reglas del núcleo (solo lo invocan), y el modelo no cambia los límites de la Skill: la aprobación sigue siendo humana, Pair nunca hace commits y Release no despliega. El nivel se ajusta con datos de calidad, latencia y coste, no por preferencia de modelo.

## Las siete Skills y su estado

| Skill | Responsabilidad | Dependencias | Fuente en v1 |
|---|---|---|---|
| Project-Init | Comprender el repositorio y crear `.ai/BRAIN.md` | Ninguna | Núcleo + adaptador canónicos |
| Backlog | Dividir una idea en historias verticales, sin criterios ni implementación | Ninguna | Núcleo + adaptador canónicos |
| Story | Refinar una historia: criterios Given/When/Then y plan temporal | Backlog (entrada) | Núcleo + adaptador canónicos |
| Pair | Implementar con TDD en pasos pequeños; nunca hace commits | Story (plan aprobado) | Núcleo + adaptador canónicos |
| Brain | Consultar y actualizar la memoria; ejecuta Knowledge Update | Project-Init | Núcleo + adaptador canónicos |
| Review | Verificaciones deterministas y revisión asistida; solo lectura | Ninguna obligatoria | Núcleo + adaptador canónicos |
| Release | Preparar y controlar la entrega; no integra ni despliega | Review (evidencias) | Núcleo + adaptador canónicos |

`Project-Init` y `Brain` son responsabilidades distintas. `Brain` ejecuta la fase 6 (`Knowledge Update`); no existe una octava Skill.

## Decisiones de la v1 (auditoría 2026-11-27)

1. **Núcleo vs. adaptador**: el núcleo portable no contiene frontmatter. `name`, `description` y `disable-model-invocation: true` pertenecen al adaptador OpenCode (equivalente a `metadata.opencode/autoinvoke: false` en OpenCode V2).
2. **Instalación**: el adaptador se copia a `.opencode/skills/<nombre>/SKILL.md` y se sustituye `canonical_repo_path` por la ruta local del repositorio canónico. No se usan enlaces simbólicos (Windows) ni se guarda una copia del núcleo en el consumidor.
3. **Contexto de memoria**: Backlog, Story y Pair pueden consultar `.ai/BRAIN.md` como contexto opcional; solo Brain lo requiere. Review tampoco lo exige.
4. **Estructura del índice**: Project-Init genera nueve secciones; Brain añade «Historias cerradas» como décima sección durante el Knowledge Update.
5. **Alcance de Release**: es preparación y control. No hace commits, push, merges, modifica protecciones, ejecuta CI/CD, crea PRs, despliega ni resuelve bloqueos. La aprobación humana se solicita durante la ejecución y nunca se infiere del silencio.
6. **Commits**: los ejecuta el desarrollador. Los pasos de commit de la metodología describen acciones humanas, no automáticas.
7. **Criterios de aceptación**: se formalizan en Given/When/Then al refinar con Story; las historias experimentales se rigen por su evidencia verificable. Los criterios se marcan `[x]` al cerrar.
8. **Instantáneas históricas**: los informes y copias de `.ai/BRAIN.md` en `experiments/` conservan el estado de su ejecución; no se reescriben.
9. **Portado de las Skills originales (2026-11-27)**: Backlog, Story y Pair se llevaron al repositorio canónico sin traducir ni reformular su contenido; los adaptadores en español solo describen la invocación y la delegación a OpenCode.

## Flujo operativo v1

```
Project-Init → Backlog → Story → Pair → Review → Release → Knowledge Update (Brain)
```

- `Project-Init` crea el índice; si ya existe `.ai/`, no lo sobrescribe sin autorización.
- `Backlog` divide una idea en historias verticales pequeñas, sin criterios de aceptación ni detalles de implementación.
- `Story` produce un `plan.md` temporal aprobado por el desarrollador.
- `Pair` implementa en ciclos Red → Green → Refactor y propone el commit; no lo ejecuta.
- `Review` genera un informe informativo; no modifica código ni bloquea integraciones.
- `Release` comprueba que el informe de Review corresponde exactamente a los cambios y solicita aprobación explícita; genera un informe de entrega.
- `Brain` consolida el conocimiento en «Historias cerradas», marca entradas obsoletas con fecha y, si no quedan tareas pendientes, elimina `plan.md`.
- El Brain se consulta de forma transversal como contexto; la integración, los commits y el despliegue dependen del desarrollador y de las políticas del proyecto.
