# Neo-Synquork · Arquitectura

Este directorio contiene la implementación principal de Neo-Synquork, organizada por responsabilidades para separar la coordinación de la aplicación, la lógica de dominio, la presentación y la personalización visual.

## Estructura

```text
neo_synquork/
├── __init__.py
├── __main__.py
├── cli.py
├── controllers/
├── core/
├── themes/
└── views/
```

## Módulos

| Módulo | Responsabilidad |
|---|---|
| `controllers/` | Coordinación de la aplicación y navegación. |
| `core/` | Lógica de dominio y operaciones con proyectos. |
| `themes/` | Carga, validación y administración de temas. |
| `views/` | Renderizado de la interfaz y componentes TUI. |

## Punto de entrada

- `__main__.py`: permite ejecutar el paquete como módulo.
- `cli.py`: contiene la interfaz de entrada de la aplicación.

## Flujo general

Neo-Synquork organiza su funcionamiento alrededor de tres responsabilidades:

1. **Control:** coordina las interacciones.
2. **Dominio:** proporciona operaciones y datos de los proyectos.
3. **Presentación:** representa la información en la terminal.

El sistema de temas complementa este flujo proporcionando la configuración visual.

## Documentación de módulos

- [Controllers](controllers/README.md)
- [Core](core/README.md)
- [Themes](themes/README.md)
- [Views](views/README.md)

## Criterios arquitectónicos

- Separar la lógica de dominio de la presentación.
- Mantener los controladores como responsables de coordinación.
- Centralizar la personalización visual en el sistema de temas.
- Evitar dependencias innecesarias entre módulos.

La arquitectura continúa evolucionando junto con las funcionalidades del proyecto.
