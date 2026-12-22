# Ejemplo de invocación: Release

> Anexo v1.1. Las reglas completas están en `skills/release/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill release sobre <RUTA_DEL_PROYECTO>.
Sigue las reglas de skills/release/SKILL.md del repositorio canónico.
Objetivo de entrega: <BASE_Y_PUNTA_O_REFERENCIA_AL_CONTENIDO_LOCAL>.
Criterios vigentes: <FUENTE_Y_REVISION_DEL_ACUERDO>.
Informe de Review: <REFERENCIA_AL_INFORME>.
Controles del proyecto: <RECETA_O_REFERENCIA>.
Genera el informe de entrega aplicando las decisiones humanas y los límites
del núcleo.
```

## Salida esperada

Informe informativo con uno de los dictámenes del núcleo: avance bloqueado, solicitud de integración preparable con integración pendiente o apto para integrar. Incluye motivo y siguiente paso.

## Modelo sugerido

**E** (económico) para el control formal. Las decisiones de preparación e integración corresponden a la persona responsable. Ver [modelos](../models.md).
