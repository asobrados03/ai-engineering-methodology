# Guía de uso y plantillas

Ejemplos prácticos para invocar las siete Skills y recomendaciones orientativas de modelo. Es un **anexo operativo**, no metodología canónica.

## Regla de oro

La fuente metodológica única sigue siendo `skills/<skill>/SKILL.md`. Los prompts de `prompts/` son ejemplos de **invocación**: indican qué Skill usar, sobre qué repositorio y con qué contexto, pero no repiten sus reglas. Si cambia un núcleo, se revisa su prompt de ejemplo; no al revés.

## Entrada del proyecto

Copia este fragmento en las instrucciones que ya usa el proyecto y completa los campos.

```text
Tarea: <historia o incidencia y referencia a sus criterios>.
Límites: <cambios, recursos y efectos autorizados>.
Receta: <comprobación existente o referencia>.
Canónico: <raíz accesible> en <revisión acordada>.
Codex CLI: lee solo <raíz>/skills/<skill>/SKILL.md.
OpenCode: invoca <skill> si su adaptador apunta al mismo núcleo. Si no está instalado, usa la misma lectura explícita.
Antes de aplicar la skill, confirma que el núcleo es legible y que coincide con la fuente y revisión acordadas. Si falla la ruta o hay conflicto, avisa y detente.
Consulta el resto del contexto solo cuando lo requiera la tarea.
Traspaso: <raíz>/templates/session-handoff.md al interrumpir o retomar el trabajo.
Al retomar, compara los criterios guardados con los vigentes. Si han cambiado, detente y solicita nueva conformidad humana. El permiso de escritura no la sustituye.
```

Si usas cambios locales del canónico, identifica el commit de partida y el contenido revisado. Consulta la [receta de verificación](#receta-de-verificación-por-proyecto) para concretar cada control.

Al interrumpir, completa el [traspaso de sesión](session-handoff.md) con el acuerdo y su revisión, el estado Git, la evidencia y la referencia al informe de Review si existe, el bloqueo y el próximo paso. Deja referencias accesibles para retomar sin el historial de la conversación. Al retomar, contrasta los criterios, las instrucciones y la receta vigentes antes de repetir operaciones con efectos. Si cambió un criterio, pide nueva conformidad.

## Uso cotidiano

Completa la [entrada del proyecto](#entrada-del-proyecto) y acuerda la [receta de verificación](#receta-de-verificación-por-proyecto). Da al cliente la tarea, el repositorio y la revisión acordada del canónico.

Los ejemplos usan `$skill` cuando el cliente admite esa sintaxis y tiene un adaptador instalado que apunta al núcleo acordado. OpenCode dispone de adaptadores para las siete skills, si se instalan en el proyecto. Para Codex, esta guía utiliza lectura explícita. El repositorio no incluye un adaptador nativo para ese cliente. Usa la forma de invocación del cliente o, como alternativa portable, sustituye `$<skill>` en cualquier ejemplo por «Lee `<raíz-canónica>/skills/<skill>/SKILL.md` y aplica sus instrucciones a esta tarea».

| Skill | Propósito | Cuándo usarla | Invocación breve | Resultado esperado |
|---|---|---|---|---|
| project-init · [núcleo](../skills/project-init/SKILL.md) · [ejemplo](prompts/project-init.md) | Inicializar el índice de memoria a partir del repositorio. | Al incorporar un proyecto sin índice. | `$project-init Inspecciona <repo> e inicializa su índice de memoria.` | `.ai/BRAIN.md` con referencias a las fuentes existentes. |
| backlog · [núcleo](../skills/backlog/SKILL.md) · [ejemplo](prompts/backlog.md) | Dividir una idea en historias que entreguen valor de extremo a extremo. | Cuando una iniciativa aún necesita descomponerse. | `$backlog Divide <iniciativa> en historias de valor.` | Una propuesta de backlog con una línea por historia. |
| story · [núcleo](../skills/story/SKILL.md) · [ejemplo](prompts/story.md) | Refinar una sola historia. | Justo antes de construirla. | `$story Refina <historia> y propón criterios y miniplan.` | Historia con criterios Given/When/Then, alcance y miniplan para aprobación. |
| pair · [núcleo](../skills/pair/SKILL.md) · [ejemplo](prompts/pair.md) | Implementar una historia acordada en ciclos guiados por verificaciones. | Con la historia y el plan aprobados. | `$pair Usa <plan aprobado> y <receta>. Propón la lista de verificaciones.` | Lista para aprobación y, después, cambios en ciclos pequeños con resultados observables. |
| brain · [núcleo](../skills/brain/SKILL.md) · [ejemplo](prompts/brain.md) | Consultar o mantener la memoria ya inicializada. | Para recuperar una decisión vigente o registrar aprendizaje al cerrar una historia. | `$brain Consulta las decisiones sobre <tema> en <repo> y cita su fuente.` | Respuesta con fuente o, si se pidió una actualización, `.ai/BRAIN.md` actualizado con evidencia. |
| review · [núcleo](../skills/review/SKILL.md) · [ejemplo](prompts/review.md) | Verificar cambios con la receta del proyecto y revisarlos frente a los criterios. | Cuando haya un alcance listo para revisión. | `$review Revisa <alcance> con <criterios y revisión> y <receta>.` | Informe con alcance, resultados vinculados a los criterios y hallazgos con evidencia. |
| release · [núcleo](../skills/release/SKILL.md) · [ejemplo](prompts/release.md) | Evaluar si el objetivo vigente puede avanzar hacia la entrega. | Antes de preparar o decidir una integración, con el informe de Review. | `$release Evalúa <objetivo> con <criterios vigentes>, <informe de Review> y <controles>.` | Informe con dictamen, motivo, controles pendientes y siguiente paso. |

### Recorrido recomendado

- **Inicialización.** Usa Project-Init si falta el índice. Si ya existe, consulta o mantén la memoria con Brain cuando haga falta.
- **Desarrollo.** Descompón iniciativas con Backlog. Toma una historia con Story y ejecuta el acuerdo con Pair.
- **Mantenimiento.** Empieza en la fase que corresponda al cambio. Un arreglo pequeño con criterios y alcance acordados puede ir directamente a Review. Usa Brain para consultar decisiones o proponer actualizaciones respaldadas por evidencia.
- **Continuidad.** Sigue en la misma sesión mientras trabajes sobre la misma historia y puedas recuperar el acuerdo y la evidencia con claridad. Abre otra sesión al cambiar de historia, al pedir una Review independiente o si conviene retomar con contexto limpio. Si cambias de cliente o interrumpes el trabajo, deja el [traspaso de sesión](session-handoff.md) y retoma desde las referencias vigentes con la regla de la [entrada del proyecto](#entrada-del-proyecto).
- **Entrega.** Revisa el alcance con Review y lleva su informe a Release junto con el objetivo vigente. Las decisiones de entrega son humanas. Al cerrar la historia, usa Brain para consolidar el conocimiento confirmado.

Consulta el [flujo operativo de la metodología](../METHODOLOGY.md#5-flujo-de-trabajo-operativo) para adaptar el recorrido a tu proyecto.

## Contenido

- `prompts/project-init.md`, `backlog.md`, `story.md`, `pair.md`, `brain.md`, `review.md`, `release.md`: un ejemplo de invocación por Skill, con la salida esperada y el nivel de modelo sugerido.
- `models.md`: niveles de modelo, recomendación por Skill y reglas de uso.

## Receta de verificación por proyecto

Incluye una entrada por control en las instrucciones del proyecto o enlaza la receta que ya se usa. Indica el criterio y su revisión, cuándo es obligatorio y qué resultado lo acredita.

- Para un comando existente, indica el directorio, la invocación o selector y los recursos y efectos autorizados.
- Para un resultado de CI, enlaza el control existente y señala qué resultado consultar.
- Para una alternativa manual, indica los pasos de la comprobación manual, el entorno pertinente y quién debe confirmarla.

El [ejemplo de Review](prompts/review.md) muestra cómo aportar la receta al solicitar la revisión.

### Ejemplo reproducible con dos etiquetas públicas

Supón que quieres verificar la incorporación de las plantillas de memoria. Usa una copia de este repositorio con las etiquetas `v1.1.1` y `v1.2.0`. Registra sus commits de base y punta con `git rev-parse v1.1.1^{commit} v1.2.0^{commit}` en Bash. Ejecuta los dos controles de solo lectura desde la raíz. Los cambios locales quedan fuera del intervalo.

| Criterio y revisión | Control obligatorio antes de la entrega | Resultado esperado |
|---|---|---|
| Alcance, revisión 1 | `git diff --name-status v1.1.1 v1.2.0` | Solo se modifican `METHODOLOGY.md` y `README.md` y se añaden cinco archivos en `global-brain/`, enumerados abajo. |
| Formato, revisión 1 | `git diff --check v1.1.1 v1.2.0` | Código 0 sin diagnósticos. |

Las cinco altas son `BRAIN.md`, `engineering-principles.md`, `lessons-learned.md`, `methodology.md` y `preferences.md`. Si falta alguna etiqueta, deja el control pendiente y registra el motivo. El resultado de formato solo acredita ese control. Una suite con cero pruebas pertinentes sigue pendiente aunque devuelva código 0.

## Diagnóstico breve de Codex en PowerShell

1. Distingue la pausa metodológica de Pair de la solicitud técnica del cliente. Registra la versión de Codex, la shell, el directorio, la operación, el perfil de aprobación y el sandbox observables, y quién decidió. Sanea los argumentos y marca lo que se desconozca.
2. Identifica la invocación envolvente (`powershell.exe -NoProfile -Command 'Get-Location'`) y el comando interior (`Get-Location`). Comprueba qué representación evalúa tu versión del cliente. El texto de la solicitud por sí solo puede ser insuficiente para distinguirlas.
3. Si la versión admite `codex execpolicy check` y dispones de una copia autorizada de las reglas pertinentes, contrasta ambas representaciones con ejemplos inocuos en solo lectura. El resultado corresponde a esas reglas y entradas. Para determinar la autoridad efectiva, considera también el sandbox, el perfil de aprobación y el entorno. Conserva las protecciones y remite cualquier excepción a decisión humana.

Para compartir el diagnóstico, reemplaza rutas, usuarios y recursos privados por ejemplos ficticios. Omite las credenciales y las reglas locales.

## Mantenimiento

`python -B scripts/validate.py` comprueba la estructura del repositorio canónico, incluidas las referencias de los prompts a sus núcleos y la presencia de las plantillas.
