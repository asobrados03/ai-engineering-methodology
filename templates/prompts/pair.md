# Ejemplo de invocación: Pair

> Anexo v1.1. Las reglas completas están en `skills/pair/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa skills/pair/SKILL.md del canónico con el plan aprobado en plan.md.
Propón la lista de pruebas (nombres y nivel) para mi aprobación.
Después de aprobarla, completa un ciclo conforme al núcleo y muestra el rojo y el verde.

Para autorizar un lote, te indicaré «haz N ciclos» o «ejecuta la lista aprobada completa».
En el segundo caso, N es el número de ciclos pendientes de la lista aprobada.
Aplica las paradas del núcleo. Tramita los permisos técnicos del cliente por separado.
```

## Salida esperada

Una Vertical Slice implementada en ciclos Red → Green (→ Refactor solo a petición), con puntos de commit propuestos y ningún commit ejecutado por la IA.

## Modelo sugerido

**F** (iteración rápida): importa la latencia y el coste por paso. Reserva un modelo R para el primer test o refactors complejos. Ver `templates/models.md`.
