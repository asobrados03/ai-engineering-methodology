# ai-engineering-methodology

Repositorio canónico de la metodología *AI-Augmented Software Engineering* y de su biblioteca reutilizable de Skills.

## Propósito

Almacenar la fuente oficial de la metodología (`METHODOLOGY.md`), de las Skills metodológicas (Project-Init, Backlog, Story, Pair, Brain, Review y Release) y de sus adaptadores, para que puedan consumirse desde cualquier laboratorio o proyecto profesional sin mantener copias independientes del núcleo.

Este repositorio no es un laboratorio de experimentos: aquí vive solo la definición canónica, separada de sus adaptadores por herramienta.

## Qué incluye el arnés

La [metodología](METHODOLOGY.md) describe el flujo de trabajo. Cada una de las siete Skills tiene un núcleo portable en `skills/` y un adaptador en `adapters/opencode/`. La [guía de uso cotidiano](templates/README.md#uso-cotidiano) explica cuándo invocar cada Skill y qué resultado esperar.

Para probar el flujo, toma una historia pequeña, por ejemplo, filtrar un catálogo por título. Con Story acuerda el comportamiento cuando no haya coincidencias. Con Pair aprueba la lista de pruebas y observa cada ciclo. Pide una Review independiente del cambio y usa su informe para evaluar la entrega con Release.

**Alcance de la validación.** Las comprobaciones funcionales son parciales. En Codex se puede indicar la lectura explícita del núcleo. El repositorio solo incluye adaptadores para OpenCode. Comprueba en tu versión cómo se descubren e invocan. Queda por validar el flujo completo en ambos clientes y la continuidad entre ellos.

**Al retomar una sesión**, verifica que siguen vigentes los criterios. El cliente puede pedir permiso de escritura y omitir la nueva conformidad humana. Si cambiaron los criterios, detente y confirma el acuerdo revisado antes de continuar.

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

Acuerda con la persona responsable la tarea, los límites y la revisión del repositorio canónico. Guarda las instrucciones y los adaptadores previos e identifica qué archivos vas a crear. Si varios proyectos leen de una misma ruta, prepara los cambios en una copia separada y actualiza cada referencia solo tras la aprobación del proyecto correspondiente.

Completa la [entrada del proyecto](templates/README.md#entrada-del-proyecto). Para la lectura explícita basta con que el cliente tenga acceso al núcleo de la revisión acordada. Para usar los adaptadores de OpenCode, instala los archivos en un proyecto existente.

### Instalación de adaptadores

Desde la raíz del repositorio canónico, usa una sesión de PowerShell que permita ejecutar el script según la política de tu entorno. Sustituye la ruta de ejemplo por la del proyecto consumidor.

```powershell
.\setup.ps1 -Target "C:\ruta\al\proyecto-consumidor"
```

Si usas `powershell.exe -File` en Windows PowerShell 5.1, indica también la ruta canónica para evitar que el instalador reciba una ruta vacía.

```powershell
powershell.exe -NoProfile -File .\setup.ps1 -Target "..\proyecto-consumidor" -CanonicalRepoPath .
```

En macOS o Linux, usa Bash con `setup.sh` guardado con finales de línea LF.

```bash
bash ./setup.sh /ruta/al/proyecto-consumidor
```

Por defecto, los scripts conservan los adaptadores existentes. Copian los que faltan a `.opencode/skills/<skill>/SKILL.md` del consumidor y sustituyen el placeholder `canonical_repo_path` por la ruta real de este repositorio. Para reemplazar también los existentes, guarda una copia y usa `-Force` en PowerShell o `FORCE=1` en Bash.

Para instalar a mano, copia cada adaptador al mismo destino, completa el valor de `canonical_repo_path` y sustituye `<canonical_repo_path>` en la ruta de lectura. Los adaptadores leen el núcleo desde esa ubicación. Un cambio de revisión allí afecta a todos sus consumidores. Verifica la ruta y la revisión antes de invocar una Skill, también en los archivos que el instalador haya omitido. Las rutas generadas pueden contener datos personales. Revisa los archivos antes de compartirlos.

Si falta el índice de memoria, invoca explícitamente `project-init` sobre el proyecto objetivo para generar `.ai/BRAIN.md`.

### Reversión

- **Canónico.** Contrasta el candidato con el estado previo y retira solo los cambios del MVP mediante una diferencia revisada. Conserva ediciones ajenas y personalizaciones posteriores. Comprueba las referencias afectadas y vuelve a ejecutar el validador del canónico.
- **Consumidor.** Restaura la revisión canónica anterior y las instrucciones y adaptadores que guardaste antes de adoptar. Retira solo las incorporaciones de esa adopción y conserva las personalizaciones posteriores. Comprueba que cada cliente vuelve a localizar la fuente acordada con el proyecto.

## Validación

Antes de publicar o tras modificar una Skill, comprobar que los siete núcleos y sus adaptadores siguen siendo coherentes:

```bash
python scripts/validate.py
```

La comprobación verifica que existe cada par núcleo/adaptador, que el núcleo no tiene frontmatter, que el adaptador declara `name`, `description` y `disable-model-invocation: true`, y que delega en `<canonical_repo_path>/skills/<skill>/SKILL.md`. Devuelve código de salida 1 si encuentra algún problema.

El workflow `.github/workflows/validate.yml` ejecuta esa comprobación en cada push y pull request y, además, prueba `setup.sh` en Ubuntu: instala los siete adaptadores en un consumidor temporal y verifica que no quede ningún placeholder sin resolver. Estas pruebas de estructura e instalación no acreditan el comportamiento de un cliente de IA. El validador también comprueba que exista un prompt por Skill que apunte a su núcleo y que `templates/models.md` mencione las siete Skills.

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

## Reglas de uso

1. **Núcleo vs. adaptador**: el núcleo portable no contiene frontmatter. `name`, `description` y `disable-model-invocation: true` pertenecen al adaptador OpenCode.
2. **Instalación**: el adaptador se copia a `.opencode/skills/<nombre>/SKILL.md` y se sustituye `canonical_repo_path` por la ruta local del repositorio canónico. No se usan enlaces simbólicos (Windows) ni se guarda una copia del núcleo en el consumidor.
3. **Contexto de memoria**: Backlog, Story y Pair pueden consultar `.ai/BRAIN.md` como contexto opcional; solo Brain lo requiere. Review tampoco lo exige.
4. **Estructura del índice**: Project-Init genera nueve secciones; Brain añade «Historias cerradas» como décima sección durante el Knowledge Update.
5. **Alcance de Release**: es preparación y control. No hace commits, push, merges, modifica protecciones, ejecuta CI/CD, crea PRs, despliega ni resuelve bloqueos. La aprobación humana se solicita durante la ejecución y nunca se infiere del silencio.
6. **Commits**: los ejecuta el desarrollador. Los pasos de commit de la metodología describen acciones humanas, no automáticas.
7. **Criterios de aceptación**. Story los formaliza en Given/When/Then. Registra la revisión del acuerdo y vincula cada resultado al criterio que comprueba.
8. **Evidencias**. Conserva los informes previos como registro histórico. Antes de reutilizar un resultado, comprueba su vigencia para el cambio actual.

## Flujo operativo v1

```
Project-Init → Backlog → Story → Pair → Review → Release → Knowledge Update (Brain)
```

- `Project-Init` crea el índice; si ya existe `.ai/`, no lo sobrescribe sin autorización.
- `Backlog` divide una idea en historias verticales pequeñas, sin criterios de aceptación ni detalles de implementación.
- `Story` produce un `plan.md` temporal aprobado por el desarrollador.
- `Pair` implementa en ciclos Red → Green y refactoriza con autorización. Propone el commit y deja su ejecución al desarrollador.
- `Review` aplica los controles acordados y documenta resultados, evidencias y limitaciones sin modificar el código.
- `Release` contrasta las evidencias con el objetivo vigente. Distingue la autorización para preparar una solicitud de la aprobación definitiva para integrar y emite un dictamen.
- `Brain` consolida el conocimiento en «Historias cerradas», marca entradas obsoletas con fecha y, si no quedan tareas pendientes, elimina `plan.md`.
- El Brain se consulta de forma transversal como contexto; la integración, los commits y el despliegue dependen del desarrollador y de las políticas del proyecto.
