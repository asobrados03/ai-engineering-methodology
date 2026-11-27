# Skill Project-Init — Núcleo portable

## Responsabilidad
Comprender el estado real de un repositorio e inicializar su índice de memoria. Project-Init inspecciona el repositorio y genera `.ai/BRAIN.md`, un índice que orienta a cualquier agente sobre qué existe y dónde consultar los detalles, sin duplicar documentación ni inventar convenciones.

## Entrada
Ruta al repositorio a inspeccionar.

## Salida
Un único archivo `.ai/BRAIN.md` en la raíz del repositorio inspeccionado, con el índice de memoria del proyecto.

## Procedimiento de inspección
Revisar, solo si existen, en este orden:

1. Propósito y estado: documentación principal y backlog del proyecto.
2. Tecnologías y dependencias: manifiesto de lenguaje, archivo de bloqueo y versión declarada.
3. Estructura y componentes: árbol de directorios y módulos fuente.
4. Arquitectura existente y sus evidencias: documentación y decisiones ya registradas.
5. Convenciones identificables: reglas escritas y patrones repetidos y confirmados.
6. Documentación y decisiones existentes, con sus rutas.
7. Tests y mecanismos de validación: suites y comandos documentados.
8. Herramientas y procedimientos de desarrollo: recetas de ejecución.
9. Problemas conocidos y deuda técnica: solo si están documentados como tales.
10. Memoria previa: si existe `.ai/`, no sobrescribir sin autorización.

Cada hallazgo se escribe con la ruta de su fuente. Si la fuente no existe, se marca como ausente. Si hay evidencia parcial o contradictoria, se marca como pendiente de confirmación.

## Reglas de evidencia
- **Hecho verificado**: afirmación respaldada por un archivo existente, citado en el índice con su ruta.
- **No documentado**: se buscó la categoría y no hay evidencia. Se escribe literalmente «No documentado»; no se crea un archivo vacío para simular que existe conocimiento.
- **Pendiente de confirmación**: evidencia incompleta o contradictoria. Se registra la duda y la fuente, sin decidir por el agente.
- **Hipótesis**: nunca se escribe como hecho. Si merece conservarse, se incluye bajo «Pendiente de confirmación» con esa etiqueta explícita.
- **Convenciones**: solo si están escritas o son evidentes y repetidas. No se deducen de una sola ocurrencia.
- **Deuda técnica**: solo si el repositorio la documenta como tal.
- No se inventan convenciones, decisiones, arquitectura ni deuda técnica.

## Diseño del índice `.ai/BRAIN.md`
- Documento único y acotado: índice, no documentación exhaustiva. Enuncia qué existe y dónde está; no copia el README.
- Cabecera con fecha, repositorio inspeccionado y aviso de instantánea manual, sin actualización automática.
- Secciones previstas:
  - Visión general (propósito, estado, tecnologías)
  - Arquitectura
  - Dominio
  - Decisiones
  - Convenciones
  - Problemas conocidos y deuda
  - Flujos de desarrollo
  - Trabajo actual
  - Reglas de memoria
- Cada sección contiene «Ver: <ruta>» si hay fuente, o «No documentado».
- La estructura es referencia: si una categoría no aplica al repositorio, se marca como ausente y no se fuerza su creación.
- La décima sección «Historias cerradas» no la crea Project-Init: la añade Brain durante el Knowledge Update al cerrar la primera historia (decisión de la auditoría v1, 2026-11-27).

## Reglas de salida
- Generar únicamente `.ai/BRAIN.md`.
- No modificar código de aplicación.
- No sobrescribir documentación existente sin autorización.
- No crear subdirectorios de memoria (`architecture/`, `decisions/`, `knowledge/`, `workflows/`, `state/`) a menos que ya existan.
- El índice no debe duplicar el README ni convertirse en documentación exhaustiva.
