import shutil
import subprocess
import sys
from pathlib import Path

from neo_synquork.controllers.navigation_controller import NavigationController
from neo_synquork.core.scanner import scan_projects
from neo_synquork.views.dashboard import Dashboard
from neo_synquork.views.terminal import Terminal
from neo_synquork.themes import ThemeManager


def open_project(project: Path) -> None:
    if not project.is_dir():
        print(f"\n  Project not found: {project}")
        input("\n  Press Enter to continue...")
        return

    subprocess.run(
        ["nvim", "-c", "Neotree show"],
        cwd=project,
        check=False,
    )


def main():
    theme_manager = ThemeManager()

    if theme_manager.current is None:
        raise RuntimeError("No themes available")

    theme = theme_manager.current

    projects = scan_projects()
    controller = NavigationController(projects)

    try:
        with Terminal() as terminal:
            sys.stdout.write("\033[?25l")

            while controller.running:
                terminal.clear()

                height = shutil.get_terminal_size().lines
                controller.set_visible_items(
                    Dashboard.visible_capacity(height)
                )

                Dashboard.render(
                    controller.items,
                    controller.index,
                    controller.offset,
                    controller.visible_items,
                    theme,
                )

                key = terminal.read_key()
                action = controller.handle_key(key)

                if action == "refresh":
                    controller.items = scan_projects()
                    controller.index = min(
                        controller.index,
                        max(len(controller.items) - 1, 0),
                    )
                    controller.ensure_visible()

                elif action == "select":
                    terminal.__exit__(None, None, None)
                    open_project(controller.selected)
                    terminal.__enter__()

                elif action == "cancel":
                    continue

    except KeyboardInterrupt:
        pass

    finally:
        sys.stdout.write("\033[?25h\033[0m\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
