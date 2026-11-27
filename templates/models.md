# Modelos sugeridos por Skill (anexo v1.1)

> Recomendaciones orientativas, revisadas el 2026-11-27. Los nombres de familia son ejemplos, no requisitos: comprueba disponibilidad, coste y políticas de tu organización antes de aplicarlos. **El modelo nunca modifica los límites de una Skill**: la aprobación humana, el no-commit de Pair y el no-despliegue de Release se mantienen con cualquier modelo.

## Niveles de capacidad

| Nivel | Para qué | Ejemplos de familia (orientativos) |
|---|---|---|
| **R** — alto razonamiento | Ambigüedad, decisiones, síntesis con evidencias | Claude Opus, GPT *reasoning*, Gemini Pro |
| **F** — iteración rápida | Ciclos cortos, coste por paso bajo | Claude Sonnet/Haiku, GPT mini, Gemini Flash |
| **E** — económico / determinista | Comprobaciones formales y repetitivas | modelos mini, o ningún modelo si bastan comandos locales |

## Recomendación por Skill

| Skill | Nivel | Por qué | Límite que no cambia |
|---|---|---|---|
| Project-Init | **R** | Sintetizar un repositorio real citando fuentes, sin inventar convenciones | No sobrescribe `.ai/` sin autorización |
| Backlog | **R** | Product thinking: dividir en slices atómicos sin detalle técnico | No decide arquitectura |
| Story | **R** | Resolver ambigüedades y formular criterios verificables | El plan necesita aprobación del desarrollador |
| Pair | **F** | Muchas iteraciones Red → Green; importa más la latencia que el razonamiento extenso | Nunca hace commits ni debilita tests |
| Brain | **R** | Conservar trazabilidad y detectar contradicciones en la memoria | No convierte hipótesis en hechos |
| Review | **R** + herramientas locales | La revisión asistida necesita criterio; las verificaciones deterministas las ejecutan las herramientas del repo | Solo lectura; no bloquea integraciones |
| Release | **E** | Control formal de criterios, evidencias y aprobación; no requiere creatividad | No commitea, no despliega, no infiere aprobación |

## Reglas de uso

1. Empezar por el nivel indicado y ajustar con datos: si cambias de modelo, registra el motivo (calidad, latencia o coste) en la memoria del proyecto, no en el núcleo de la Skill.
2. Si empeoran las métricas de la sección 9 de `METHODOLOGY.md` (rework, regresiones, intervención humana), revisar primero el modelo y el contexto antes de cambiar la metodología.
3. Para Pair, priorizar iteraciones cortas: un modelo R puede ser útil para el primer test o un refactor complejo, pero no hace falta en cada paso.
4. Review y Release apoyan las decisiones en evidencias verificables; un modelo más capaz no sustituye a las verificaciones deterministas ni a la aprobación explícita.
5. No se fija un proveedor: la metodología es agnóstica y el modelo es una elección de herramienta, igual que el adaptador.
