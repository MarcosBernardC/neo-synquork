# Themes

El módulo `themes` administra la apariencia visual de Neo-Synquork mediante definiciones externas en formato TOML.

Su objetivo es separar los colores, símbolos y propiedades visuales de la lógica de presentación.

## Estructura

```text
themes/
├── __init__.py
├── loader.py
├── manager.py
└── models.py
```

## Componentes

### `models.py`

Define las estructuras de datos utilizadas para representar los temas.

### `loader.py`

Se encarga de cargar y procesar las definiciones de temas.

### `manager.py`

Administra los temas disponibles, su descubrimiento, selección y persistencia.

### `__init__.py`

Expone los componentes principales del módulo.

## Temas incluidos

Las definiciones se encuentran en el directorio raíz `themes/`:

```text
themes/
├── carbon-academia/
│   └── theme.toml
└── carbon-academia-light/
    └── theme.toml
```

- **Carbon Academia:** variante oscura.
- **Carbon Academia Light:** variante clara.

## Configuración del usuario

La configuración persistente se almacena en:

`~/.config/neo-synquork/config.toml`

Los temas personalizados pueden almacenarse en:

`~/.config/neo-synquork/themes/`

## Flujo de funcionamiento

1. Descubrir las definiciones de temas disponibles.
2. Cargar y validar sus archivos TOML.
3. Registrar los temas válidos.
4. Restaurar la selección anterior.
5. Aplicar y persistir los cambios de selección.

## Criterio de diseño

Los temas deben poder modificarse sin alterar la lógica de los componentes visuales.
