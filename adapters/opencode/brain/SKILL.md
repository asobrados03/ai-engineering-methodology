---
name: brain
description: Consulta y actualiza el índice de memoria persistente del proyecto (`.ai/BRAIN.md`).
disable-model-invocation: true
---

# Skill Brain — Adaptador OpenCode

## Adaptación para OpenCode
Este fichero es el punto de entrada que OpenCode descubre en `.opencode/skills/brain/SKILL.md`. Contiene exclusivamente lo específico de OpenCode: frontmatter, forma de invocación y reglas de ejecución en esta herramienta.

No duplica el contenido metodológico del núcleo portable. La fuente metodológica única es `skills/brain/SKILL.md` del repositorio canónico de metodología.

## Configuración
Antes de usar esta skill en un consumidor, editar la propiedad `canonical_repo_path` para que apunte al repositorio canónico `ai-engineering-methodology` en ese ordenador.

```
canonical_repo_path: <ruta al repositorio ai-engineering-methodology>
```

## Invocación
Invocar explícitamente la skill sobre un repositorio objetivo. El agente debe:
1. Leer el núcleo portable desde `<canonical_repo_path>/skills/brain/SKILL.md`.
2. Aplicar el procedimiento de consulta o actualización del índice `.ai/BRAIN.md` del repositorio objetivo.
3. Generar o actualizar `.ai/BRAIN.md` siguiendo las reglas del núcleo.

La invocación es exclusivamente explícita por parte del usuario. No hay ejecución automática ni desatendida.

## Reglas de delegación
- El núcleo metodológico se lee siempre desde el repositorio canónico, nunca desde este fichero.
- No se mantiene copia independiente del núcleo en el consumidor.
- Todas las afirmaciones del índice generado deben citar rutas reales del repositorio inspeccionado.
