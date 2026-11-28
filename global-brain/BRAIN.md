# Global Brain

> Memoria transversal del desarrollador. Independiente de cualquier repositorio.
> Aquí vive tu forma de trabajar como ingeniero de software, no conocimiento de un proyecto concreto.

> **Regla:** no almacenes código privado, credenciales ni conocimiento específico de una empresa. Este archivo viaja contigo, no con el proyecto.

## 1. Filosofía de desarrollo

- Principio central: el criterio de ingeniería del desarrollador es el elemento central; la IA acelera, no sustituye el juicio.
- Vertical Slices: cada historia entrega funcionalidad completa y verificable.
- Incremental development: no se planifica exhaustivamente todo el sistema de golpe.
- Emergent architecture: las abstracciones aparecen cuando existe una necesidad real.
- AI Pair Programming: la IA implementa; el desarrollador dirige y valida.
- Test-Driven Development: tests antes del código de producción.
- Persistent Memory: el conocimiento relevante sobrevive a las sesiones.
- Traceability: los cambios y decisiones importantes son justificables.
- Progressive Automation: la autonomía aumenta según la fiabilidad demostrada.
- Human-in-the-loop: las decisiones de riesgo requieren supervisión humana.

## 2. Principios metodológicos

Resumido de `METHODOLOGY.md` para consulta rápida:

| ID | Principio | Aplicación |
|----|-----------|------------|
| P01 | Human-led engineering | Tú conservas la responsabilidad técnica. |
| P02 | Vertical Slices | Cada historia entrega valor completo y verificable. |
| P03 | Incremental development | Nada de planificación exhaustiva inicial. |
| P04 | Emergent architecture | Abstracciones solo cuando las necesites. |
| P05 | AI Pair Programming | IA escribe, tú decides. |
| P06 | Test-Driven Development | Tests primero. |
| P07 | Persistent Memory | Conocimiento entre sesiones. |
| P08 | Traceability | Decisiones justificables. |
| P09 | Progressive Automation | Autonomía demostrada, no asumida. |
| P10 | Human-in-the-loop | Riesgos con supervisión. |

## 3. Preferencias de interacción con agentes

Rellena esta sección con tu forma de trabajar con IA:

- Estilo de respuesta deseado (breve / detallado con evidencias).
- Formato de commits preferido.
- Nivel de autonomía por defecto (L0 manual, L1 asistido, L2 supervisado).
- Modelos preferidos por tipo de tarea (razonamiento vs. iteración rápida).
- Límites que nunca quieres que el agente cruce sin preguntar.

## 4. Skills reutilizables

Lista de Skills que usas habitualmente y en qué orden:

```
Project-Init → Backlog → Story → Pair → Review → Release → Knowledge Update (Brain)
```

## 5. Estándares generales de calidad

- TDD estricto: Rojo → Verde → Refactor, un paso a la vez.
- Nunca modificar tests existentes para forzar un estado verde.
- Revisar siempre el `git diff` antes de commitear.
- Commit messages descriptivos y atómicos.
- `.ai/BRAIN.md` en cada proyecto como índice de memoria; nunca documentación exhaustiva.

## 6. Aprendizajes técnicos transferibles

Conocimiento que aplica a varios proyectos (no a uno concreto):

- <ejemplo: patrón de validación que funcionó bien en tres proyectos>
- <ejemplo: configuración de linter que reduce ruido>
- <ejemplo: comando de CI que detectó regresiones temprano>

## 7. Estado y mantenimiento

- Última actualización: YYYY-MM-DD
- Revisar trimestralmente para depurar información obsoleta o contradictoria.
- Cambios aquí se versionan en Git como cualquier otro archivo del repositorio.
