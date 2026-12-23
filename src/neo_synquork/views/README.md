# Views

El módulo `views` contiene los componentes responsables de representar la información y construir la interfaz de terminal de Neo-Synquork.

La interfaz utiliza secuencias ANSI para controlar la presentación visual sin depender de frameworks externos de TUI.

## Estructura

```text
views/
├── __init__.py
├── components.py
├── dashboard.py
└── terminal.py
```

## Componentes

### `components.py`

Contiene componentes visuales reutilizables para construir la interfaz.

### `dashboard.py`

Implementa la presentación principal del dashboard, incluyendo la visualización de proyectos y su selección.

### `terminal.py`

Contiene las funcionalidades relacionadas con la presentación y el control de la terminal.

## Características de presentación

- Renderizado mediante secuencias ANSI.
- Interfaz inspirada en Vim.
- Símbolos Nerd Font.
- Dashboard con información de proyectos.
- Desplazamiento dinámico.
- Personalización mediante el motor de temas.

## Relación con otros módulos

- `controllers/`: proporciona la coordinación de las interacciones.
- `core/`: proporciona los datos relacionados con los proyectos.
- `themes/`: proporciona las propiedades visuales de la interfaz.

## Criterio de diseño

La presentación debe permanecer separada de las reglas del dominio y de la coordinación de la aplicación.

Los componentes visuales deben favorecer la reutilización y mantener una estructura clara.
