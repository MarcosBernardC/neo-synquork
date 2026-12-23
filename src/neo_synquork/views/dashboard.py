from pathlib import Path
import sys

from wcwidth import wcswidth

from neo_synquork.themes.models import Theme


class Dashboard:
    WIDTH = 54

    @classmethod
    def visible_capacity(cls, height: int) -> int:
        return max(1, (height - 7) // 3)

    @staticmethod
    def symbol(theme: Theme, name: str, fallback: str) -> str:
        return theme.symbols.get(name, fallback)

    @staticmethod
    def display_width(value: str) -> int:
        return max(0, wcswidth(value))

    @classmethod
    def render(
        cls,
        items: list[Path],
        index: int,
        offset: int,
        visible_items: int,
        theme: Theme,
    ) -> None:
        width = cls.WIDTH

        start = offset + 1 if items else 0
        end = min(offset + visible_items, len(items))

        horizontal = theme.fg("border", "─" * width)

        def separator() -> str:
            return horizontal

        def line(content: str = "", visible_length: int = 0) -> str:
            padding = max(0, width - visible_length)
            return f"{content}{' ' * padding}"

        title = "NEO-SYNQUORK"
        subtitle = "Project navigator"

        counter = f"{index + 1:02d} / {len(items):02d}" if items else "00 / 00"

        subtitle_width = cls.display_width(subtitle)
        counter_width = cls.display_width(counter)
        spacing = max(1, width - subtitle_width - counter_width)

        subtitle_line = (
            theme.fg("muted", subtitle)
            + " " * spacing
            + theme.fg("secondary", counter)
        )

        lines = [
            "",
            line(
                theme.fg("primary", title),
                cls.display_width(title),
            ),
            line(subtitle_line, width),
            separator(),
            "",
        ]

        visible = items[offset:offset + visible_items]

        if not visible:
            empty = cls.symbol(theme, "empty", "∅")
            message = f"  {empty} No projects found"

            lines.append(
                line(
                    theme.fg("muted", message),
                    cls.display_width(message),
                )
            )

        pointer_symbol = cls.symbol(theme, "pointer", "❯")
        folder_symbol = cls.symbol(theme, "folder", "📁")

        for i, item in enumerate(visible, start=offset):
            selected = i == index

            marker = pointer_symbol if selected else " "
            relative_path = item.parent.relative_to(Path.home())

            pointer = (
                theme.fg("primary", marker)
                if selected else " "
            )

            folder = theme.fg("primary", folder_symbol)

            name = (
                theme.fg("selection_foreground", item.name)
                if selected
                else theme.fg("secondary", item.name)
            )

            prefix = f" {marker} {folder_symbol} "
            content = f" {pointer} {folder} {name}"

            lines.append(
                line(content, cls.display_width(prefix + item.name))
            )

            path_text = f"     {relative_path}"

            lines.append(
                line(
                    theme.fg("muted", path_text),
                    cls.display_width(path_text),
                )
            )

        lines.extend([
            separator(),
            line(
                theme.fg(
                    "secondary",
                    "j/k Navigate  gg/G First/Last  Enter Open",
                ),
                cls.display_width(
                    "j/k Navigate  gg/G First/Last  Enter Open"
                ),
            ),
            line(
                theme.fg("muted", "r Rescan  q Quit  Esc Cancel"),
                cls.display_width("r Rescan  q Quit  Esc Cancel"),
            ),
        ])

        sys.stdout.write(
            "\033[H" + "\r\n".join(lines) + "\033[J"
        )
        sys.stdout.flush()
