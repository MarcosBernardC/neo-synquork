from pathlib import Path
import sys

from neo_synquork.themes.models import Theme


class Dashboard:
    WIDTH = 54

    @classmethod
    def visible_capacity(cls, height: int) -> int:
        return max(1, (height - 9) // 3)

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

        border = theme.fg("border", "|")

        horizontal = (
            theme.fg("border", "+")
            + theme.fg("border", "-" * width)
            + theme.fg("border", "+")
        )

        def row(
            content: str = "",
            visible_length: int = 0,
        ) -> str:
            padding = max(0, width - visible_length)
            return f"{border}{content}{' ' * padding}{border}"

        lines = [
            horizontal,
            row(
                theme.fg("primary", " NEO-SYNQUORK"),
                len(" NEO-SYNQUORK"),
            ),
            row(
                theme.fg("muted", " Vim-style project navigator"),
                len(" Vim-style project navigator"),
            ),
            horizontal,
            row(
                theme.fg(
                    "secondary",
                    f" PROJECTS  [{start}-{end}/{len(items)}]",
                ),
                len(f" PROJECTS  [{start}-{end}/{len(items)}]"),
            ),
            row(),
        ]

        visible = items[offset:offset + visible_items]

        if not visible:
            message = theme.fg("muted", " No projects found")
            lines.append(row(message, len(" No projects found")))

        pointer_symbol = theme.symbols.get("pointer", "❯")

        for i, item in enumerate(visible, start=offset):
            selected = i == index
            marker = pointer_symbol if selected else " "

            relative_path = item.parent.relative_to(Path.home())

            if selected:
                pointer = theme.fg("primary", marker)
                name = theme.fg("selection_foreground", item.name)
            else:
                pointer = " "
                name = theme.fg("secondary", item.name)

            name_content = f" {pointer} {name}"
            name_length = len(f" {marker} {item.name}")

            path = theme.fg("muted", str(relative_path))
            path_content = f"   {path}"
            path_length = len(f"   {relative_path}")

            lines.append(row(name_content, name_length))
            lines.append(row(path_content, path_length))
            lines.append(row())

        lines.extend([
            row(
                theme.fg(
                    "secondary",
                    " j/k: Move  gg/G: First/Last  Enter: Select",
                ),
                len(" j/k: Move  gg/G: First/Last  Enter: Select"),
            ),
            row(
                theme.fg("muted", " r: Rescan  q: Quit  Esc: Cancel"),
                len(" r: Rescan  q: Quit  Esc: Cancel"),
            ),
            horizontal,
        ])

        sys.stdout.write(
            "\033[H" + "\r\n".join(lines) + "\r\n"
        )
        sys.stdout.flush()
