# Preferencias de interacción con agentes

Rellena esta sección con tu forma personal de trabajar con herramientas de IA.

## Estilo de respuesta

- Ej: "Respuestas breves con código y una línea de justificación."
- Ej: "Siempre muestra el `diff` antes de pedirme que apruebe un cambio."

## Formato de commits

- Ej: `tipo(alcance): descripción` (ej. `feat(usuario): añade endpoint de login`).
- Ej: commits atómicos, separados por funcionalidad y refactor.

## Nivel de autonomía por defecto

| Proceso | Nivel inicial | Evolución deseada |
|---------|---------------|-------------------|
| Análisis del repositorio | L1 | L2 |
| Consulta del Brain | L2 | L3 |
| Creación de backlog | L1 | L2 |
| Refinamiento de historias | L1 | L2 |
| Implementación TDD | L1 | L2 |
| Actualización de memoria | L1 | L2 |
| Revisión de código | L1 | L3 |
| Creación de PR | L1 | L2 |
| Integración en main | L0 | L1/L2 según política |
| Despliegue en producción | L0 | Según autorización explícita |

## Modelos preferidos

- Alto razonamiento (planificación, Backlog, Story, Brain, Review): <tu modelo preferido>
- Iteración rápida (Pair): <tu modelo preferido>
- Económico/determinista (Release): <tu modelo preferido>

## Límites innegociables

- El agente nunca hace commits, push ni merges directamente.
- El agente nunca despliega a producción.
- El agente nunca modifica tests existentes para forzar un verde.
- El agente no infiere aprobaciones del silencio.
