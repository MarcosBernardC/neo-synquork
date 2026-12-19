# Neo-Synquork

**Gestor local de proyectos Git con interfaz TUI inspirada en Vim.**

Neo-Synquork nace para centralizar la organización, navegación y seguimiento de proyectos de desarrollo almacenados localmente, manteniendo una conexión sencilla con su presencia pública en GitHub y un portfolio personal.

El objetivo es tener una herramienta ligera, rápida y completamente controlada desde la terminal para gestionar proyectos sin depender de interfaces gráficas ni servicios externos.

## Objetivos

- **Descubrimiento:** localizar y registrar repositorios Git almacenados en el equipo.
- **Organización:** clasificar proyectos según su estado de desarrollo.
- **Navegación:** acceder rápidamente a los proyectos y abrirlos en Neovim.
- **Seguimiento:** cambiar estados y organizar directorios de proyectos.
- **Portfolio:** seleccionar qué proyectos se publican y exportar sus datos en JSON.
- **Gestión local:** mantener proyectos personales aunque no estén publicados en GitHub.

## Estados de los proyectos

Los proyectos se organizan en cuatro categorías:

| Estado | Descripción |
|---|---|
| `active` | Proyectos en desarrollo. |
| `completed` | Proyectos finalizados. |
| `paused` | Proyectos temporalmente detenidos. |
| `other` | Proyectos locales que no encajan en las categorías anteriores. |

La clasificación local es independiente de la publicación en el portfolio.

## Interfaz

Neo-Synquork utiliza una interfaz de terminal (TUI) inspirada en la experiencia de navegación de Vim.

La interacción prioriza los atajos de teclado:

| Tecla | Acción |
|---|---|
| `j` / `k` | Mover selección. |
| `↑` / `↓` | Navegar por la lista. |
| `gg` | Ir al primer elemento. |
| `G` | Ir al último elemento. |
| `Enter` | Seleccionar. |
| `Esc` | Cancelar o regresar. |
| `q` | Salir. |
| `/` | Buscar. |
| `:` | Ejecutar comandos. |

La interfaz se desarrollará sin dependencias externas de renderizado, utilizando secuencias ANSI y controles nativos de terminal.

## Arquitectura

El proyecto sigue el patrón **MVC (Model-View-Controller)**:

- `models/`: representación y estado de los proyectos.
- `views/`: interfaz de terminal y componentes visuales.
- `controllers/`: navegación, interacción y coordinación.
- `core/`: operaciones de dominio, descubrimiento, movimiento y portfolio.
- `config/`: configuración de la aplicación.

## Tecnologías

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Git
- ANSI Escape Sequences
- Unittest

Sin dependencias externas para la interfaz de terminal.

## Instalación y desarrollo

```fish
git clone git@github.com:MarcosBernardC/neo-synquork.git
cd neo-synquork

uv sync
uv run neo-synquork
```

Ejecutar las pruebas:

```fish
uv run python -m unittest discover -s tests -v
```

## Roadmap

- [x] Inicializar el proyecto Python.
- [x] Implementar navegación básica estilo Vim.
- [x] Crear la primera interfaz TUI con secuencias ANSI.
- [ ] Completar la arquitectura MVC.
- [ ] Implementar descubrimiento automático de repositorios Git.
- [ ] Registrar, listar y buscar proyectos.
- [ ] Abrir proyectos desde la TUI con Neovim.
- [ ] Gestionar estados y movimiento de proyectos.
- [ ] Administrar proyectos publicados en el portfolio.
- [ ] Exportar información del portfolio a JSON.
- [ ] Añadir pruebas unitarias y de integración para el núcleo.

## Filosofía

Neo-Synquork busca ser una herramienta pequeña, extensible y transparente.

La terminal es el espacio de trabajo, Vim es la inspiración y los proyectos son el centro de la experiencia.

---

**Estado:** desarrollo temprano.

**Repositorio:** [MarcosBernardC/neo-synquork](https://github.com/MarcosBernardC/neo-synquork)
