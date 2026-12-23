# Neo-Synquork

**Gestor local de proyectos Git con interfaz TUI inspirada en Vim.**

Neo-Synquork es una herramienta de terminal diseñada para centralizar la organización y navegación de proyectos de desarrollo almacenados localmente.

Su propósito es ofrecer un entorno ligero, rápido y personalizable para descubrir repositorios Git, navegar entre proyectos y acceder directamente a ellos desde Neovim.

> La terminal es el espacio de trabajo. Vim es la inspiración. Los proyectos son el centro de la experiencia.

## Características

- **Descubrimiento automático:** localiza repositorios Git almacenados en el equipo.
- **Navegación Vim:** selección mediante teclado y desplazamiento dinámico.
- **Integración con Neovim:** abre proyectos directamente con Neo-tree.
- **Dashboard TUI:** interfaz de terminal con renderizado ANSI y símbolos Nerd Font.
- **Motor de temas:** personalización visual mediante archivos TOML.
- **Persistencia:** conserva la selección del tema entre ejecuciones.
- **Ejecución independiente:** permite utilizar un binario sin instalar Python ni uv en tiempo de ejecución.

## Interfaz

Neo-Synquork utiliza una interfaz de terminal que prioriza la navegación mediante teclado.

| Atajo | Acción |
|---|---|
| `j` / `k` | Mover selección |
| `↑` / `↓` | Navegar |
| `gg` | Ir al primer elemento |
| `G` | Ir al último elemento |
| `Enter` | Abrir proyecto |
| `Esc` | Cancelar o regresar |
| `q` | Salir |
| `/` | Buscar |
| `:` | Comandos |

## Temas

Neo-Synquork incorpora dos temas:

- **Carbon Academia:** variante oscura.
- **Carbon Academia Light:** variante clara.

Los temas personalizados pueden almacenarse en:

`~/.config/neo-synquork/themes/`

La configuración se conserva en:

`~/.config/neo-synquork/config.toml`

## Instalación

### Desde el código fuente

Requisitos: Python 3.12 o superior y [uv](https://docs.astral.sh/uv/).

```bash
git clone git@github.com:MarcosBernardC/neo-synquork.git
cd neo-synquork
uv sync
uv run neo-synquork
```

### Binario independiente

Puedes compilar el ejecutable con PyInstaller.

```bash
uv run pyinstaller \
    --clean \
    --noconfirm \
    --onefile \
    --name neo-synquork \
    --paths src \
    --add-data "themes:themes" \
    src/neo_synquork/__main__.py
```

El ejecutable se genera en `dist/neo-synquork`.

Para instalarlo:

```bash
install -Dm755 dist/neo-synquork ~/.local/bin/ns
```

Después podrás ejecutarlo desde cualquier directorio:

```bash
ns
```

Asegúrate de que `~/.local/bin` esté incluido en tu `PATH`.

## Documentación técnica

La documentación de desarrollo se encuentra junto al código fuente.

- [Arquitectura general](src/neo_synquork/README.md)
- [Controllers](src/neo_synquork/controllers/README.md)
- [Core](src/neo_synquork/core/README.md)
- [Themes](src/neo_synquork/themes/README.md)
- [Views](src/neo_synquork/views/README.md)

## Estado del proyecto

**Desarrollo temprano · `0.1.0` en preparación.**

Neo-Synquork continúa en desarrollo. Algunas funcionalidades de gestión y organización de proyectos todavía forman parte del roadmap.

## Filosofía

Una herramienta pequeña, extensible y transparente.

Sin frameworks innecesarios para renderizar la terminal, con control directo sobre los proyectos locales y una experiencia centrada en el teclado.

---

**Repositorio:** [MarcosBernardC/neo-synquork](https://github.com/MarcosBernardC/neo-synquork)
