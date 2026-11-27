---
name: backlog
description: Turns a software idea or a discussed feature into a backlog of short, vertical user stories. No acceptance criteria or implementation.
disable-model-invocation: true
---

# Skill Backlog — Adaptador OpenCode

## Adaptación para OpenCode
Este fichero es el punto de entrada que OpenCode descubre en `.opencode/skills/backlog/SKILL.md`. Contiene exclusivamente lo específico de OpenCode: frontmatter, forma de invocación y reglas de ejecución en esta herramienta.

No duplica el contenido metodológico del núcleo portable. La fuente metodológica única es `skills/backlog/SKILL.md` del repositorio canónico de metodología.

## Configuración
Antes de usar esta skill en un consumidor, editar la propiedad `canonical_repo_path` para que apunte al repositorio canónico `ai-engineering-methodology` en ese ordenador.

```
canonical_repo_path: <ruta al repositorio ai-engineering-methodology>
```

## Invocación
Invocar explícitamente la skill sobre un repositorio objetivo. El agente debe:
1. Leer el núcleo portable desde `<canonical_repo_path>/skills/backlog/SKILL.md`.
2. Aplicar el procedimiento de conversación y las reglas de división del núcleo.
3. Proponer el backlog siguiendo el formato definido en el núcleo.

La invocación es exclusivamente explícita por parte del usuario. No hay ejecución automática ni desatendida.

## Reglas de delegación
- El núcleo metodológico se lee siempre desde el repositorio canónico, nunca desde este fichero.
- No se mantiene copia independiente del núcleo en el consumidor.
- El backlog propuesto se rige por las reglas y el formato del núcleo; este adaptador no añade contenido metodológico.
