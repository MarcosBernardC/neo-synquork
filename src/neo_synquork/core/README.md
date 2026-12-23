# Core

El módulo `core` contiene la lógica central de Neo-Synquork y las operaciones relacionadas con los proyectos almacenados localmente.

## Estructura

```text
core/
├── __init__.py
├── mover.py
├── portfolio.py
├── project.py
└── scanner.py
```

## Componentes

### `project.py`

Contiene la representación de los proyectos gestionados por la aplicación.

### `scanner.py`

Implementa el descubrimiento de repositorios Git almacenados localmente.

### `mover.py`

Contiene la funcionalidad relacionada con el movimiento de proyectos entre directorios.

### `portfolio.py`

Agrupa la lógica relacionada con el portfolio de proyectos.

## Responsabilidades

- Representar los proyectos.
- Descubrir repositorios Git.
- Proporcionar operaciones relacionadas con la organización de proyectos.
- Centralizar la lógica asociada al portfolio.

## Relación con otros módulos

- `controllers/`: coordina las operaciones del núcleo.
- `views/`: consume la información que necesita presentar.

## Criterio de diseño

El núcleo debe mantener su independencia respecto a la presentación visual y concentrar las reglas y operaciones propias del dominio.

La presencia de un componente en este módulo no implica que todas sus funcionalidades estén integradas en la interfaz de usuario.
