# AI-Augmented Software Engineering

> **METODOLOGÍA DE DESARROLLO · Versión 1.2.0**

**Enfoque:** Vertical Slices + Augmented Coding + Persistent Memory + Progressive Agentic Automation.

**Filosofía:** ingeniería de software dirigida por personas, potenciada por IA y respaldada por procesos verificables.

Esta metodología toma como punto de partida el documento *Guía de Desarrollo de Software con IA: Vertical Slices & Augmented Coding*, conservando sus tres pilares, sus tres Skills originales y sus mecanismos de control.

A partir de ahí, incorpora las capacidades de memoria persistente, revisión especializada y automatización progresiva del concepto Software Factory.

> **Estado actual de la implementación:** están disponibles las siete Skills (`skills/`), el adaptador OpenCode (`adapters/opencode/`), el `global-brain/` con memoria transversal del desarrollador y, como anexo operativo, los ejemplos de invocación, los modelos sugeridos y las plantillas operativas (ADR, story-plan, review-report, session-handoff) en `templates/`. Los adaptadores `generic`, `claude-code` y `codex` que aparecen más adelante son **diseño propuesto**, no contenido de esta versión. La estructura real y las decisiones vigentes están en `README.md`.

La metodología tendrá cuatro objetivos:

1. Mantener el criterio de ingeniería del desarrollador como elemento central.
2. Aprovechar la IA para acelerar el análisis, implementación y verificación.
3. Evitar la pérdida de conocimiento entre sesiones, historias y desarrolladores.
4. Evolucionar hacia procesos autónomos sin sacrificar mantenibilidad, seguridad ni control.

---

## 1. Principios fundamentales

Estos son los principios que deben respetar tanto el desarrollador como cualquier agente que participe en el desarrollo.

| ID  | Principio               | Aplicación                                                   |
| --- | ----------------------- | ------------------------------------------------------------ |
| P01 | Human-led engineering   | El desarrollador conserva la responsabilidad técnica.        |
| P02 | Vertical Slices         | Cada historia entrega funcionalidad completa y verificable.  |
| P03 | Incremental development | No se planifica exhaustivamente todo el sistema.             |
| P04 | Emergent architecture   | Las abstracciones aparecen cuando existe una necesidad real. |
| P05 | AI Pair Programming     | La IA implementa; el desarrollador dirige y valida.          |
| P06 | Test-Driven Development | Tests antes del código de producción.                        |
| P07 | Persistent Memory       | El conocimiento relevante sobrevive a las sesiones.          |
| P08 | Traceability            | Los cambios y decisiones importantes son justificables.      |
| P09 | Progressive Automation  | La autonomía aumenta según la fiabilidad demostrada.         |
| P10 | Human-in-the-loop       | Las decisiones de riesgo requieren supervisión humana.       |

Un principio especialmente importante: la memoria no debe convertirse en una especificación exhaustiva que condicione todo el desarrollo. Su función es conservar el conocimiento ya adquirido, no anticipar decisiones que todavía no es necesario tomar.

---

## 2. Arquitectura general de la metodología

La metodología se organiza en tres niveles de memoria, siete fases operativas (de la 0 a la 6) y una capa transversal de automatización.

### Niveles de memoria

| Nivel | Nombre          | Descripción                                  | Contenido                                                          |
| ----- | --------------- | -------------------------------------------- | ------------------------------------------------------------------ |
| 1     | Global Brain    | Conocimiento transversal del desarrollador.  | Preferencias · Metodología · Estándares · Skills · Aprendizajes generales |
| 2     | Project Brain   | Conocimiento persistente de cada proyecto.   | Arquitectura · ADR · Dominio · Convenciones · Incidencias · Deuda técnica |
| 3     | Working Context | Conocimiento temporal de la tarea actual.    | Backlog · Historia · `plan.md` · Tests · Diff · Estado de ejecución |

### Ciclo operativo

| Fase | Nombre           | Descripción                  |
| ---- | ---------------- | ---------------------------- |
| 0    | Initialization   | Conocer el proyecto          |
| 1    | Backlog          | Definir funcionalidades      |
| 2    | Story            | Refinar una historia         |
| 3    | Pair             | Implementar con TDD          |
| 4    | Review           | Verificar los cambios        |
| 5    | Release          | Integrar y entregar          |
| 6    | Knowledge Update | Consolidar el conocimiento   |

Los resultados relevantes de cada historia actualizan el Project Brain y, cuando corresponda, el Global Brain.

La automatización y la supervisión humana actúan transversalmente sobre todas las fases.

### 2.1. Nivel 1: Global Brain

Es independiente de los repositorios y representa la forma de trabajar del desarrollador como ingeniero de software.

Contendrá:

- Filosofía de desarrollo.
- Principios metodológicos.
- Preferencias de interacción con agentes.
- Skills reutilizables.
- Estándares generales de calidad.
- Aprendizajes técnicos transferibles entre proyectos.

Por ejemplo, si se descubre que un determinado procedimiento de revisión funciona especialmente bien en varios proyectos, puede incorporarse al Global Brain.

No debe almacenar código privado, credenciales ni conocimiento específico de una empresa.

### 2.2. Nivel 2: Project Brain

Cada proyecto tiene su propia memoria.

Contiene información que un agente necesita conocer antes de proponer o implementar cambios:

- Arquitectura actual y componentes.
- Tecnologías y dependencias.
- Reglas de negocio.
- Convenciones del repositorio.
- Decisiones arquitectónicas.
- Problemas conocidos.
- Deuda técnica.
- Procedimientos de testing y despliegue.

La información del proyecto nunca se comparte automáticamente con otros proyectos.

### 2.3. Nivel 3: Working Context

Es el contexto de trabajo de una historia concreta.

Se conserva:

- Historia seleccionada.
- Criterios de aceptación.
- Exclusiones de alcance.
- Plan mínimo de implementación.
- Progreso de los tests.
- Cambios pendientes.
- Bloqueos y siguiente paso.

El `plan.md` continúa siendo temporal, como en la metodología original. No hace falta convertir cada historia en documentación permanente.

---

## 3. Estructura de directorios

Organización propuesta, que separa las instrucciones reutilizables, la memoria global y la memoria específica de cada proyecto.

### 3.1. Repositorio independiente: `ai-engineering-methodology`

Estructura actual del repositorio:

```text
ai-engineering-methodology/
│
├── README.md
├── LICENSE
├── .gitignore
├── METHODOLOGY.md
├── setup.ps1 / setup.sh
├── scripts/validate.py
│
├── global-brain/                 ← memoria transversal del desarrollador
│   ├── BRAIN.md
│   ├── methodology.md
│   ├── engineering-principles.md
│   ├── preferences.md
│   └── lessons-learned.md
│
├── skills/                       ← núcleo portable
│   ├── project-init/
│   │   └── SKILL.md
│   ├── backlog/
│   │   └── SKILL.md
│   ├── story/
│   │   └── SKILL.md
│   ├── pair/
│   │   └── SKILL.md
│   ├── brain/
│   │   └── SKILL.md
│   ├── review/
│   │   └── SKILL.md
│   └── release/
│       └── SKILL.md
│
├── adapters/opencode/            ← adaptador OpenCode
│   ├── project-init/
│   │   └── SKILL.md
│   ├── backlog/
│   │   └── SKILL.md
│   ├── story/
│   │   └── SKILL.md
│   ├── pair/
│   │   └── SKILL.md
│   ├── brain/
│   │   └── SKILL.md
│   ├── review/
│   │   └── SKILL.md
│   └── release/
│       └── SKILL.md
│
├── templates/                    ← anexo operativo: prompts, modelos y plantillas
│   ├── README.md
│   ├── models.md
│   ├── ADR.md
│   ├── story-plan.md
│   ├── review-report.md
│   ├── session-handoff.md
│   └── prompts/
│       ├── project-init.md
│       ├── backlog.md
│       ├── story.md
│       ├── pair.md
│       ├── brain.md
│       ├── review.md
│       └── release.md
│
└── .github/workflows/validate.yml
```

Los adaptadores `generic`, `claude-code` y `codex` son **diseño propuesto** para versiones futuras, no contenido de esta versión.

Este repositorio sería la referencia metodológica del desarrollador, no una dependencia que cada proyecto tenga que instalar o ejecutar.

Las adaptaciones específicas de herramientas traducirían las instrucciones a sus respectivos mecanismos, sin duplicar la metodología.

### 3.2. Estructura de cada proyecto

```text
project/
│
├── README.md
├── AGENTS.md                 # Si la herramienta lo soporta
│
├── .ai/
│   ├── BRAIN.md
│   │
│   ├── architecture/
│   │   ├── overview.md
│   │   └── components.md
│   │
│   ├── decisions/
│   │   └── ADR-001-example.md
│   │
│   ├── domain/
│   │   └── business-rules.md
│   │
│   ├── conventions/
│   │   └── coding-standards.md
│   │
│   ├── knowledge/
│   │   ├── known-issues.md
│   │   ├── lessons-learned.md
│   │   └── technical-debt.md
│   │
│   ├── workflows/
│   │   ├── testing.md
│   │   └── deployment.md
│   │
│   └── state/
│       ├── backlog.md
│       └── current-work.md
│
├── docs/
├── src/
├── tests/
│
└── plan.md                   # Solo durante una historia
```

Dos decisiones importantes:

- `README.md` documenta el proyecto para personas y desarrolladores.
- `.ai/BRAIN.md` actúa como índice de memoria para los agentes. No debe contener toda la documentación, sino indicar qué consultar y cuándo.

El archivo `AGENTS.md` sería opcional y contendría instrucciones de entrada compatibles con las herramientas que lo admitan. No debe asumirse que todas las herramientas interpretan los mismos archivos.

---

## 4. Sistema de memoria persistente

Este es uno de los componentes diferenciadores de la metodología. Conviene diseñarlo bien desde el principio.

### 4.1. El Brain como índice de conocimiento

El archivo `.ai/BRAIN.md` será el punto de entrada para cualquier agente.

Su estructura:

```markdown
# Project Brain

## 1. Project Overview
- Purpose:
- Current status:
- Main technologies:

## 2. Architecture
See:
- architecture/overview.md
- architecture/components.md

## 3. Domain Knowledge
See:
- domain/business-rules.md

## 4. Technical Decisions
See:
- decisions/

## 5. Conventions
See:
- conventions/coding-standards.md

## 6. Known Issues and Technical Debt
See:
- knowledge/known-issues.md
- knowledge/technical-debt.md

## 7. Development Workflows
See:
- workflows/testing.md
- workflows/deployment.md

## 8. Current Work
See:
- state/current-work.md

## 9. Memory Rules
- Verify information against the current repository.
- Prefer approved decisions over assumptions.
- Identify outdated information.
- Never invent project conventions.
- Propose memory updates when relevant.
- Require approval for permanent architectural decisions.
```

> **Decisión v1 (auditoría 2026-11-27):** la estructura real de `.ai/BRAIN.md` tiene diez secciones. Project-Init genera las nueve listadas; Brain/Knowledge Update añade «Historias cerradas» al cerrar la primera historia.

### 4.2. Tipos de memoria y reglas de actualización

No toda la información merece persistir. Se establecen estas reglas:

| Información             | ¿Se guarda?  | Condición                        |
| ----------------------- | ------------ | -------------------------------- |
| Decisión arquitectónica | Sí           | Aprobada y justificada           |
| Regla de negocio        | Sí           | Confirmada                       |
| Convención de código    | Sí           | Acordada o consolidada           |
| Error recurrente        | Sí           | Diagnóstico verificado           |
| Solución técnica        | Sí           | Probada                          |
| Preferencia del usuario | Global       | Relevante y estable              |
| Hipótesis de la IA      | No           | Hasta verificarla                |
| Plan temporal           | No           | Se elimina al cerrar la historia |
| Información obsoleta    | Se actualiza | Nunca se conserva como vigente   |

#### ADR: Architecture Decision Records

Las decisiones arquitectónicas importantes tendrán un documento independiente.

Ejemplo:

```markdown
# ADR-001: Database Selection

- Status: Accepted
- Date: YYYY-MM-DD
- Decision makers: Development team

## Context
Why does the project need this decision?

## Decision
What have we decided?

## Alternatives
What alternatives were considered?

## Consequences
- Positive consequences
- Negative consequences
- Trade-offs

## References
Related code, requirements or documentation.
```

Una decisión nueva no debe sobrescribir silenciosamente una anterior. Se registra un nuevo ADR que la sustituya y se actualiza el estado de la decisión antigua.

### 4.3. Ciclo de vida de la memoria

1. **Conocimiento generado:** durante análisis, implementación o revisión.
2. **Propuesta de actualización:** el agente identifica qué información merece persistir.
3. **Verificación:** comprobar evidencias, vigencia y alcance.
4. **Aprobación:** el desarrollador valida los cambios permanentes.
5. **Actualización del Brain:** cambios documentados y versionados en Git.

La memoria no se actualiza después de cada mensaje. Se actualiza cuando existe conocimiento nuevo que puede afectar a decisiones futuras.

### 4.4. ¿Cómo evitar que la memoria se vuelva demasiado grande?

Se implementan cuatro mecanismos:

1. **Índice:** BRAIN.md apunta a documentos específicos.
2. **Atomicidad:** una decisión o regla debe poder entenderse sin leer decenas de documentos.
3. **Vigencia:** los documentos indican su estado y, cuando sea útil, su fecha de revisión.
4. **Depuración:** revisar periódicamente información obsoleta, duplicada o contradictoria.

No se empieza con embeddings, bases de datos vectoriales ni RAG. Markdown + Git es suficiente para una primera versión. Si el conocimiento crece hasta dificultar su recuperación, entonces se evalúa la búsqueda semántica.

---

## 5. Flujo de trabajo operativo

Las tres Skills originales (Backlog, Story y Pair) se conservan. Se añaden cuatro nuevas para cubrir inicialización, control de calidad, entrega y memoria.

### Fase 0. Project Initialization

*Nueva Skill*

**Objetivo:** construir una comprensión inicial del proyecto antes de modificarlo.

Responsabilidades:

1. Inspeccionar el repositorio y su estructura.
2. Identificar tecnologías y dependencias.
3. Analizar arquitectura existente.
4. Examinar los tests y mecanismos de CI.
5. Identificar convenciones.
6. Detectar deuda técnica y problemas conocidos.
7. Crear o actualizar el Project Brain.

> **Decisión v1 (auditoría 2026-11-27):** Project-Init crea el índice; si ya existe `.ai/`, no lo sobrescribe sin autorización. El mantenimiento posterior corresponde a Brain.

**Regla fundamental:** no reconstruir el proyecto ni proponer una arquitectura nueva sin una necesidad demostrada.

**Resultado:** Project Brain inicializado y conocimiento contrastado con el repositorio.

### Fase 1. Backlog

*Skill original*

**Objetivo:** definir un MVP mediante historias pequeñas y funcionales.

Se conserva el procedimiento original:

1. Explicar la idea.
2. Responder preguntas aclaratorias.
3. Identificar restricciones arquitectónicas reales.
4. Generar historias de usuario.
5. Comprobar que son atómicas.
6. Guardar el backlog.

Formato:

`Como [tipo de usuario], quiero [acción] para [beneficio].`

El agente debe evitar introducir detalles técnicos prematuros.

**Resultado:** `backlog.md`.

### Fase 2. Story Refinement

*Skill original*

**Objetivo:** eliminar ambigüedades de una sola historia.

El agente consulta:

- La historia seleccionada.
- El Project Brain.
- El código existente cuando sea necesario.
- Las restricciones del proyecto.

Después genera:

1. Preguntas y suposiciones.
2. Criterios de aceptación.
3. Out of Scope.
4. Plan mínimo de pruebas e implementación.

Se incorpora una regla nueva: si la historia contradice una decisión arquitectónica vigente, el agente debe señalarlo antes de continuar.

> **Decisión v1 (auditoría 2026-11-27):** la consulta del Brain en Story es contexto recomendado, no dependencia obligatoria. La Skill Brain es la única que requiere que `.ai/BRAIN.md` exista.

**Resultado:** `plan.md`, temporal y aprobado por el desarrollador.

### Fase 3. AI Pair Programming & TDD

*Skill original*

La [Skill Pair](skills/pair/SKILL.md) pide aprobación de la lista de pruebas y se detiene tras un ciclo salvo autorización para un lote. Las condiciones de parada se mantienen durante el lote.

#### Ciclo TDD

> **RED** (el test falla) → **GREEN** (código mínimo) → **REFACTOR** (mejorar diseño)

Cada iteración se verifica antes de avanzar.

Procedimiento:

1. Consultar el plan y el contexto relevante.
2. Escribir un solo test.
3. Comprobar que falla por la razón correcta.
4. Punto de commit de seguridad: el agente lo propone; lo ejecuta el desarrollador.
5. Implementar el código mínimo.
6. Ejecutar el test.
7. Revisar el diff.
8. Punto de commit: el agente lo propone; lo ejecuta el desarrollador.
9. Refactorizar únicamente cuando esté justificado y autorizado.
10. Repetir hasta completar la historia.

> **Decisión v1 (auditoría 2026-11-27):** los commits de seguridad y de cierre los ejecuta el desarrollador. La IA propone el punto y el mensaje, pero nunca hace commits; la Skill Pair declara explícitamente «Never commits».

Se mantienen las tres alarmas originales:

- Detener los bucles de correcciones tras dos intentos sin alcanzar el verde.
- Evitar código no solicitado y abstracciones prematuras.
- Impedir que la IA debilite o modifique tests existentes para conseguir un resultado satisfactorio.

**Resultado:** funcionalidad completa y verificable mediante una Vertical Slice.

### Fase 4. Quality Assurance & Review

*Nueva Skill*

**Objetivo:** verificar que la implementación satisface los requisitos y no introduce regresiones.

La [Skill Review](skills/review/SKILL.md) aplica la [receta del proyecto](templates/README.md#receta-de-verificación-por-proyecto) al alcance acordado. Registra las evidencias por criterio y deja pendientes los controles sin evidencia válida. Elige las verificaciones pertinentes entre las siguientes.

**Verificación determinista:**

- Tests unitarios e integración.
- Linters y formateadores.
- Análisis estático.
- Escaneo de dependencias.
- Análisis de seguridad automatizado.
- Comprobaciones de compilación.

**Revisión mediante IA:**

- Coherencia con la arquitectura.
- Calidad y mantenibilidad.
- Cumplimiento de criterios de aceptación.
- Posibles vulnerabilidades.
- Casos de prueba omitidos.
- Complejidad innecesaria.

Los agentes revisores no deben tener autoridad para aprobar sus propios cambios ni modificar los tests para ocultar fallos.

**Resultado:** informe de revisión con evidencias, incidencias y recomendaciones.

### Fase 5. Integration & Release

*Nueva Skill*

**Objetivo:** integrar los cambios y preparar una entrega controlada.

Procedimiento:

1. Comprobar que todos los criterios están satisfechos.
2. Ejecutar la suite de tests pertinente.
3. Revisar los commits y el diff completo.
4. Verificar documentación afectada.
5. Preparar Pull Request.
6. Ejecutar CI/CD.
7. Obtener aprobaciones necesarias.
8. Integrar y desplegar según las políticas del proyecto.

La [Skill Release](skills/release/SKILL.md) emite un informe. Comprueba que las evidencias de Review y los controles obligatorios siguen vigentes para el objetivo y los criterios acordados. Distingue la autorización para preparar la solicitud de la aprobación definitiva para integrar. Si cambia el objetivo o el acuerdo, las decisiones anteriores pierden vigencia.

El equipo y sus herramientas ejecutan el proceso de entrega. Quedan fuera de Release la escritura en Git, la apertura de solicitudes, la ejecución de CI/CD, los cambios de protecciones, la integración y el despliegue.

### Fase 6. Knowledge Update

*Nueva Skill*

**Objetivo:** consolidar el conocimiento generado durante el desarrollo.

Al terminar una historia:

- ¿Ha cambiado la arquitectura?
- ¿Se ha aprobado alguna decisión nueva?
- ¿Se ha descubierto una regla de negocio?
- ¿Se ha identificado un problema recurrente?
- ¿Ha cambiado una convención?
- ¿Se ha generado nueva deuda técnica?

Si la respuesta es afirmativa, se propone una actualización del Project Brain.

Después:

- Se elimina `plan.md`.
- Se actualiza `current-work.md` si existe trabajo pendiente.
- Se actualiza el estado del backlog.
- Se conserva el historial mediante Git.
- Se registra el conocimiento aprobado.

No es necesario generar documentación adicional si no ha surgido conocimiento relevante.

---

## 6. Automatización progresiva

Se incorpora el concepto principal de Software Factory de Eric Risco.

No todos los procesos deben automatizarse desde el primer momento. La autonomía se adquiere gradualmente.

Se definen cuatro niveles:

| Nivel | Nombre      | Funcionamiento                                                                  |
| ----- | ----------- | ------------------------------------------------------------------------------- |
| L0    | Manual      | El agente propone y el desarrollador ejecuta.                                   |
| L1    | Asistido    | El agente ejecuta pasos pequeños con aprobación frecuente.                      |
| L2    | Supervisado | El agente completa procesos delimitados y presenta resultados para revisión.    |
| L3    | Autónomo    | El agente ejecuta procesos autorizados y verificables sin supervisión continua. |

### Matriz de autonomía

| Proceso                   | Inicial | Evolución                    |
| ------------------------- | ------- | ---------------------------- |
| Análisis del repositorio  | L1      | L2                           |
| Consulta del Brain        | L2      | L3                           |
| Creación de backlog       | L1      | L2                           |
| Refinamiento de historias | L1      | L2                           |
| Implementación TDD        | L1      | L2                           |
| Actualización de memoria  | L1      | L2                           |
| Revisión de código        | L1      | L3                           |
| Creación de PR            | L1      | L2                           |
| Integración en main       | L0      | L1/L2 según política         |
| Despliegue en producción  | L0      | Según autorización explícita |

Una condición importante: L3 no significa que la IA pueda hacer cualquier cosa. Significa que puede ejecutar automáticamente una tarea dentro de unos límites previamente autorizados.

### Evolución hacia agentes especializados

Inicialmente no hacen falta siete agentes diferentes: basta con un agente principal con distintas Skills.

Cuando el volumen y la complejidad lo justifiquen, se separan responsabilidades:

| Rol                       | Responsabilidad                      |
| ------------------------- | ------------------------------------ |
| Orchestrator / Main Agent | Coordina el trabajo y mantiene el estado |
| Architect                 | Diseño y decisiones                  |
| Builder                   | Implementación y TDD                 |
| Code Reviewer             | Calidad y mantenibilidad             |
| Security Reviewer         | Seguridad y riesgos                  |
| Test Reviewer             | Cobertura y validación               |
| Knowledge Manager         | Memoria y documentación              |
| Human Approver            | Decisiones críticas y aprobación final |

Un agente puede asumir varios roles y un mismo modelo puede desempeñar diferentes funciones. La separación debe responder a necesidades reales, no a una búsqueda artificial de más agentes.

---

## 7. Diseño agnóstico respecto a herramientas

La metodología no debe depender de OpenCode, Claude Code, Codex o cualquier otro producto.

Se separan tres elementos:

| Elemento    | Qué contiene                            | Dependencia               |
| ----------- | --------------------------------------- | ------------------------- |
| Metodología | Principios, procesos y reglas           | Ninguna                   |
| Skills      | Instrucciones de trabajo reutilizables  | Formato portable          |
| Adaptadores | Configuración, herramientas y ejecución | Específica de cada agente |

Por ejemplo:

- Las instrucciones de TDD son las mismas independientemente del modelo.
- El mecanismo para ejecutar comandos puede cambiar.
- La forma de consultar archivos puede cambiar.
- El formato de las Skills puede necesitar adaptaciones.
- La política de aprobación debe mantenerse.

También se establece un contrato común para los agentes:

1. Consultar el contexto relevante antes de trabajar.
2. Declarar qué archivos necesita modificar.
3. Respetar los límites de la tarea.
4. No inventar resultados de tests.
5. Comunicar errores y bloqueos.
6. Mostrar evidencias de las operaciones realizadas.
7. Proponer actualizaciones de memoria cuando proceda.
8. No realizar operaciones fuera de los permisos concedidos.

Esto permite cambiar de herramienta sin reconstruir la metodología.

---

## 8. Las siete Skills definitivas

Esta es la biblioteca oficial de la metodología.

| Skill          | Responsabilidad                      | Entrada           | Salida              |
| -------------- | ------------------------------------ | ----------------- | ------------------- |
| `Project-Init` | Comprender e inicializar el proyecto | Repositorio       | Project Brain       |
| `Backlog`      | Dividir una iniciativa en historias  | Idea              | Propuesta de backlog |
| `Story`        | Refinar una historia                 | Historia          | `plan.md`           |
| `Pair`         | Implementar con TDD                  | Plan + código     | Vertical Slice      |
| `Brain`        | Gestionar conocimiento               | Evidencias        | Memoria actualizada |
| `Review`       | Verificar cambios                    | Alcance, criterios y receta | Informe de revisión |
| `Release`      | Evaluar la entrega                   | Objetivo, criterios, Review y controles | Dictamen de entrega |

`Project-Init` se mantiene separada de `Brain`: inicializar un proyecto y mantener su memoria son responsabilidades diferentes.

> **Decisiones v1 (auditoría 2026-11-27):**
> - «Knowledge Update» es la fase 6, ejecutada por la Skill Brain; no es una octava Skill.
> - El repositorio canónico contiene núcleo y adaptador OpenCode de las siete Skills (Backlog, Story y Pair se portaron el 2026-11-27 sin cambios en su contenido metodológico); el consumidor no guarda copias independientes del núcleo.
> - Backlog, Story y Pair no requieren `.ai/BRAIN.md`: pueden consultarlo como contexto opcional. Solo Brain lo exige.
> - El frontmatter (`name`, `description`, `disable-model-invocation: true`) pertenece al adaptador OpenCode, no al núcleo portable.

### Orden de ejecución

```mermaid
flowchart TD
    A("Project Init") --> B("Backlog")
    B --> C("Story")
    C --> D("Pair + TDD")
    D --> E("Review")
    E --> F{"¿Requiere correcciones?"}
    F -- "Sí" --> D
    F -- "No" --> G("Release")
    G --> K{"¿Historia lista para cerrar?"}
    K -- "No" --> L("Atender pendientes y reevaluar")
    K -- "Sí" --> H("Knowledge Update (Brain)")
    H --> I{"¿Quedan historias?"}
    I -- "Sí" --> C
    I -- "No" --> J("Proyecto actualizado")
```

La consulta del Brain se realiza transversalmente: no solamente al final, sino también antes de tomar decisiones durante las distintas fases.

---

## 9. Métricas para evaluar la metodología

Un aspecto que no estaba suficientemente desarrollado en la guía original es medir si realmente se está mejorando el proceso.

El éxito no se mide por líneas de código generadas ni por cantidad de agentes.

Se utilizan indicadores como estos:

| Indicador               | Qué mide                                           |
| ----------------------- | -------------------------------------------------- |
| First-pass test success | Tests superados en el primer intento válido        |
| Regression rate         | Regresiones introducidas por cambios               |
| Rework rate             | Trabajo que ha sido necesario rehacer              |
| Review findings         | Problemas detectados durante revisión              |
| Memory accuracy         | Vigencia y corrección de la memoria                |
| Context retrieval       | Capacidad de recuperar información relevante       |
| Human intervention      | Intervenciones necesarias durante tareas delegadas |
| Cycle time              | Tiempo desde refinamiento hasta entrega            |

No se fijan objetivos numéricos arbitrarios desde el principio: primero se establece una línea base y después se evalúan las mejoras.

También se mide el coste de los modelos y el tiempo de ejecución cuando se utilicen agentes autónomos.

---

## 10. Plan de implantación

Esta es la parte que más importa: convertir la metodología en algo realmente utilizable.

No se construye todo el sistema antes de empezar a trabajar.

### Etapa 1 — Foundation

*Primera prioridad*

- Crear el repositorio de metodología.
- Documentar principios fundamentales.
- Crear Global Brain (hecho: `global-brain/` en este repositorio).
- Crear las plantillas ADR (hecho: `templates/`).
- Definir la estructura Project Brain.
- Adaptar las Skills originales Backlog, Story y Pair.

### Etapa 2 — Memory System

- Implementar Project Brain.
- Definir reglas de consulta y actualización.
- Incorporar registro de decisiones.
- Establecer control de vigencia.
- Probar continuidad entre sesiones.

### Etapa 3 — Quality System

- Incorporar Review.
- Definir verificaciones deterministas.
- Añadir informes de revisión.
- Incorporar Knowledge Update.
- Comprobar que no se debilitan los tests.

### Etapa 4 — Agentic Workflows

- Incorporar Project-Init y Release.
- Automatizar tareas repetibles.
- Introducir agentes especializados.
- Añadir trazabilidad.

### Etapa 5 — Software Factory

- Orquestación de procesos.
- Ejecución paralela.
- Recuperación controlada de errores.
- Evaluación automática de resultados.
- Aprobaciones por nivel de riesgo.

La primera etapa debería ser suficientemente pequeña para poder empezar a utilizarla sin que el mantenimiento de la propia metodología se convierta en otro proyecto de software.

---

## 11. Checklist operativo definitivo

Lista de uso diario (24 puntos de control).

### Inicio del proyecto

- [ ] Conocer el repositorio y su arquitectura.
- [ ] Inicializar el Project Brain.
- [ ] Identificar convenciones y restricciones.
- [ ] Comprobar las herramientas de IA autorizadas.

### Preparación de una historia

- [ ] Seleccionar una historia del backlog.
- [ ] Consultar el Brain.
- [ ] Definir criterios de aceptación.
- [ ] Definir Out of Scope.
- [ ] Aprobar el plan de implementación.

### Implementación

- [ ] Seguir TDD: Red → Green → Refactor.
- [ ] Revisar cada cambio.
- [ ] Proteger los tests existentes.
- [ ] Evitar abstracciones prematuras.
- [ ] Realizar commits frecuentes.

### Validación y entrega

- [ ] Ejecutar los tests pertinentes.
- [ ] Revisar el diff completo.
- [ ] Comprobar seguridad y calidad.
- [ ] Obtener las aprobaciones necesarias.
- [ ] Integrar y entregar.

### Memoria

- [ ] Identificar nuevo conocimiento relevante.
- [ ] Contrastar evidencias.
- [ ] Proponer actualizaciones del Brain.
- [ ] Aprobar y versionar los cambios.
- [ ] Cerrar el contexto temporal.

---

## 12. Decisiones finales de diseño

Antes de considerar estable esta metodología, conviene dejar fijadas estas decisiones:

| Decisión               | Establecimiento                       |
| ---------------------- | ------------------------------------- |
| Memoria                | Híbrida: Global Brain + Project Brain |
| Almacenamiento inicial | Markdown + Git                        |
| Recuperación           | Índice y consulta selectiva           |
| Planificación          | Backlog ligero                        |
| Unidad de desarrollo   | Vertical Slice                        |
| Implementación         | AI Pair Programming                   |
| Testing                | TDD                                   |
| Arquitectura           | Evolutiva, no especulativa            |
| Agentes                | Especializados cuando aporten valor   |
| Automatización         | Progresiva                            |
| Aprobaciones           | Según riesgo                          |
| Herramientas           | Agnósticas                            |
| Conocimiento           | Actualización controlada y versionada |

### Valoración

Esta metodología tiene una base suficientemente sólida para convertirse en un marco de trabajo profesional.

Su mayor valor no sería programar más rápido, sino evitar tres problemas que aparecen cuando se utiliza IA durante periodos prolongados:

1. **Amnesia del proyecto:** perder decisiones y contexto entre sesiones.
2. **Deriva arquitectónica:** que distintos agentes implementen soluciones incompatibles.
3. **Pérdida de control:** delegar tanto que termines aceptando código que no comprendes.

La combinación de Vertical Slices, TDD, memoria persistente y autonomía progresiva aborda directamente esos problemas.

Y hay una distinción importante: esta metodología no pretende convertir al desarrollador en un supervisor de agentes que ya no programa, sino en un ingeniero capaz de diseñar, implementar, verificar y, cuando tenga sentido, orquestar sistemas de desarrollo asistidos por IA.

**Recomendación concreta para la implantación:**

1. Usar este repositorio (`ai-engineering-methodology`) como punto de partida. Ya contiene la estructura propuesta, el Global Brain (`global-brain/`), las siete Skills (`skills/` + `adapters/opencode/`), las plantillas operativas (`templates/`), los modelos sugeridos y el instalador para consumidores (`setup.ps1` / `setup.sh`).
2. Probarlo en un proyecto real antes de introducir orquestación multiagente. Recorrer al menos una historia completa (Project-Init → Backlog → Story → Pair → Review → Release → Knowledge Update) y ajustar la metodología según los resultados.
3. Esa validación práctica será mucho más valiosa que diseñar una fábrica teórica sin haber demostrado todavía que sus procesos funcionan.