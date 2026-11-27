# Ejemplo de invocación: Pair

> Anexo v1.1. Las reglas completas están en `skills/pair/SKILL.md`; este prompt solo invoca la Skill.

## Prompt de ejemplo

```text
Usa la skill pair con el plan aprobado en plan.md. Tú eres el Driver y yo el Navigator.
Sigue las reglas de skills/pair/SKILL.md del repositorio canónico.
Propón primero la lista de tests (solo nombres y nivel) y espera mi aprobación.
Después trabaja de uno en uno: escribe un test, muestra que falla, espera,
escribe el código mínimo, muestra que pasa y para.
No modifiques tests existentes ni hagas commits: dime cuándo es buen punto
y propón el mensaje; el commit lo hago yo.
```

## Salida esperada

Una Vertical Slice implementada en ciclos Red → Green (→ Refactor solo a petición), con puntos de commit propuestos y ningún commit ejecutado por la IA.

## Modelo sugerido

**F** (iteración rápida): importa la latencia y el coste por paso. Reserva un modelo R para el primer test o refactors complejos. Ver `templates/models.md`.
