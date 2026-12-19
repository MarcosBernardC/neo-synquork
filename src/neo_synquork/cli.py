import sys

from neo_synquork.controllers.navigation_controller import (
    NavigationController,
)
from neo_synquork.views.dashboard import Dashboard
from neo_synquork.views.terminal import Terminal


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
                    terminal.clear()
                    print(f"\n  Selected: {controller.selected}")
                    print("\n  Press any key to continue...")
                    terminal.read_key()

                elif action == "cancel":
                    continue

    except KeyboardInterrupt:
        pass

    finally:
        sys.stdout.write("\033[?25h\033[0m\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
