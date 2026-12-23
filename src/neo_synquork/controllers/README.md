# Controllers

El módulo `controllers` contiene los componentes responsables de coordinar el comportamiento de Neo-Synquork y gestionar la interacción entre la aplicación, la navegación y los demás módulos.

## Estructura

```text
controllers/
├── __init__.py
├── app_controller.py
└── navigation_controller.py
```

## Componentes

### `app_controller.py`

Responsable de coordinar el funcionamiento general de la aplicación.

### `navigation_controller.py`

Gestiona la navegación dentro de la interfaz, incluyendo el desplazamiento y la selección de elementos.

La navegación está inspirada en los atajos de Vim.

## Responsabilidades

- Coordinar el flujo de ejecución de la aplicación.
- Gestionar las interacciones de navegación.
- Mantener separada la coordinación de la lógica de dominio.
- Conectar las acciones del usuario con las operaciones correspondientes.

## Relación con otros módulos

- `core/`: proporciona las operaciones relacionadas con los proyectos.
- `views/`: presenta la interfaz y sus componentes.

## Criterio de diseño

Los controladores coordinan el comportamiento de la aplicación, evitando concentrar la lógica de dominio o el renderizado visual en una misma responsabilidad.
