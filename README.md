# ai-engineering-methodology

Repositorio canónico de la metodología *AI-Augmented Software Engineering* y de su biblioteca reutilizable de Skills.

## Propósito

Almacenar la fuente oficial de las Skills metodológicas (Project-Init, Backlog, Story, Pair, Brain, Review y Release) para que puedan consumirse desde cualquier laboratorio o proyecto profesional sin mantener copias independientes.

Este repositorio no es un laboratorio de experimentos: aquí vive solo la definición canónica de las Skills, separada de sus adaptadores por herramienta.

## Estructura inicial

```
ai-engineering-methodology/
├── README.md
├── skills/          ← núcleo portable de cada Skill (independiente de la herramienta)
├── adapters/        ← adaptaciones específicas por herramienta (OpenCode, Claude Code, Codex...)
├── templates/       ← plantillas de salida (ADR, story-plan, review-report, session-handoff...)
└── global-brain/    ← aprendizaje y convenciones globales del desarrollador
```

## Estado

Repositorio en creación. No contiene todavía Skills ni contenido metodológico definitivo. La publicación en GitHub se realizará tras validar la implementación en el laboratorio de referencia (`agent-engineering-lab`).
