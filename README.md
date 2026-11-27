# ai-engineering-methodology

Repositorio canónico de la metodología *AI-Augmented Software Engineering* y de su biblioteca reutilizable de Skills.

## Propósito

Almacenar la fuente oficial de la metodología (`METHODOLOGY.md`), de las Skills metodológicas (Project-Init, Backlog, Story, Pair, Brain, Review y Release) y de sus adaptadores, para que puedan consumirse desde cualquier laboratorio o proyecto profesional sin mantener copias independientes del núcleo.

Este repositorio no es un laboratorio de experimentos: aquí vive solo la definición canónica, separada de sus adaptadores por herramienta.

## Estado real de la v1

- `METHODOLOGY.md`: metodología v1.0. Es la fuente canónica del documento; el fichero externo `Metodología AI-Augmented Software Engineering.md` queda como copia sincronizada.
- Núcleo portable y adaptador OpenCode disponibles para las siete Skills: `project-init`, `backlog`, `story`, `pair`, `brain`, `review` y `release`.
- `backlog`, `story` y `pair` se portaron el 2026-11-27 desde `agent-engineering-lab` sin modificar su contenido metodológico: se conserva el texto original en inglés y el cambio fue estructural (núcleo sin frontmatter + adaptador que delega).
- Publicación en GitHub pendiente: se realizará tras validar la implementación en el laboratorio de referencia (`agent-engineering-lab`).

## Estructura real

```
ai-engineering-methodology/
├── README.md
├── METHODOLOGY.md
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

`templates/` y `global-brain/` no existen todavía: las plantillas y el Global Brain quedan fuera del alcance de la v1.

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
- `Story` produce un `plan.md` temporal aprobado por el desarrollador.
- `Pair` implementa en ciclos Red → Green → Refactor y propone el commit; no lo ejecuta.
- `Review` genera un informe informativo; no modifica código ni bloquea integraciones.
- `Release` comprueba que el informe de Review corresponde exactamente a los cambios y solicita aprobación explícita; genera un informe de entrega.
- `Brain` consolida el conocimiento en «Historias cerradas», marca entradas obsoletas con fecha y, si no quedan tareas pendientes, elimina `plan.md`.
- El Brain se consulta de forma transversal como contexto; la integración, los commits y el despliegue dependen del desarrollador y de las políticas del proyecto.
