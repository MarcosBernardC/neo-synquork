import sys
import subprocess
from pathlib import Path

from neo_synquork.controllers.navigation_controller import (
    NavigationController,
)
from neo_synquork.views.dashboard import Dashboard
from neo_synquork.views.terminal import Terminal


PROJECTS_DIR = Path.home() / "Documents/dev/active"


def open_project(project: str) -> None:
    project_path = PROJECTS_DIR / project

    if not project_path.is_dir():
        print(f"\n  Project not found: {project_path}")
        input("\n  Press Enter to continue...")
        return

    subprocess.run(
        [
            "nvim",
            "-c",
            "Neotree show",
        ],
        cwd=project_path,
        check=False,
    )


def main():
    projects = [
        "ohm-tui",
        "showmekeyglow",
        "stillness",
        "neo-synquork",
    ]

    controller = NavigationController(projects)

    try:
        with Terminal() as terminal:
            sys.stdout.write("\033[?25l")

            while controller.running:
                terminal.clear()

                Dashboard.render(
                    controller.items,
                    controller.index,
                )

                key = terminal.read_key()
                action = controller.handle_key(key)

                if action == "select":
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
