# Estándares de ingeniería

Estándares de calidad que aplicas en todos los proyectos, independientemente del stack.

## Código y diseño

- Funcionalidad completa por historia (Vertical Slice), sin dividir por capas técnicas.
- No sobreingeniería: evita Repository, Factory, multi-tenancy, multi-idioma u offline salvo que sean indispensables hoy.
- Arquitectura emergente: añade abstracciones solo cuando la complejidad actual lo exige.

## Testing

- TDD obligatorio: escribir test, verificar que falla, escribir código mínimo, verificar que pasa.
- Un test a la vez; nunca implementar toda la historia de golpe.
- Nunca debilitar ni modificar tests existentes para ocultar fallos.
- Refactorizar solo con tests verdes y nunca mezclado con nueva funcionalidad.

## Revisión

- Revisar el `git diff` completo antes de cualquier commit.
- Si un cambio no se entiende, no se integra.
- Revisión por contexto fresco para código propio (no auto-aprobar).

## Memoria

- `.ai/BRAIN.md` como índice, no como documentación exhaustiva.
- ADR para decisiones de arquitectura importantes.
- Knowledge Update al cerrar cada historia: consolidar lo aprendido en el Project Brain.

## Seguridad

- Nunca commitear secretos, claves ni credenciales.
- Análisis de dependencias y escaneo de seguridad cuando estén disponibles.
- No asumir que una protección remota existe solo porque exista una local equivalente.
