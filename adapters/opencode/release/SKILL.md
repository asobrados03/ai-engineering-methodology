---
name: release
description: Controla la integración y entrega de cambios comprobando criterios, evidencias de Review, protecciones y aprobación humana, sin hacer commits ni despliegues.
disable-model-invocation: true
---

# Skill Release — Adaptador OpenCode

## Adaptación para OpenCode
Este fichero es el punto de entrada que OpenCode descubre en `.opencode/skills/release/SKILL.md`. Contiene exclusivamente lo específico de OpenCode: frontmatter, forma de invocación y reglas de ejecución en esta herramienta.

No duplica el contenido metodológico del núcleo portable. La fuente metodológica única es `skills/release/SKILL.md` del repositorio canónico de metodología.

## Configuración
Antes de usar esta skill en un consumidor, editar la propiedad `canonical_repo_path` para que apunte al repositorio canónico `ai-engineering-methodology` en ese ordenador.

```
canonical_repo_path: <ruta al repositorio ai-engineering-methodology>
```

## Invocación
Invocar explícitamente la skill sobre un repositorio objetivo. El agente debe:
1. Leer el núcleo portable desde `<canonical_repo_path>/skills/release/SKILL.md`.
2. Aplicar el procedimiento de control de entrega sobre el repositorio objetivo.
3. Solicitar aprobación humana explícita durante la ejecución, sin inferirla de instrucciones previas.
4. Generar un informe de entrega en Markdown siguiendo las reglas del núcleo.

La invocación es exclusivamente explícita por parte del usuario. No hay ejecución automática ni desatendida.

## Reglas de delegación
- El núcleo metodológico se lee siempre desde el repositorio canónico, nunca desde este fichero.
- No se mantiene copia independiente del núcleo en el consumidor.
- Aplicar íntegramente los límites y reglas de salida definidos en el núcleo portable (sección «Límites estrictos»); no se repiten aquí.
- Todas las afirmaciones del informe deben citar rutas reales del repositorio inspeccionado.
