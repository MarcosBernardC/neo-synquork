from pathlib import Path
import sys


class Dashboard:
    WIDTH = 54

    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[36m"
    DIM = "\033[2m"
    WHITE = "\033[97m"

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
    ) -> None:
        width = cls.WIDTH

        start = offset + 1 if items else 0
        end = min(offset + visible_items, len(items))

        lines = [
            "+" + "-" * width + "+",
            "|" + " NEO-SYNQUORK".ljust(width) + "|",
            "|" + " Vim-style project navigator".ljust(width) + "|",
            "+" + "-" * width + "+",
            "|" + f" PROJECTS  [{start}-{end}/{len(items)}]".ljust(width) + "|",
            "|" + " ".ljust(width) + "|",
        ]

        visible = items[offset:offset + visible_items]

        if not visible:
            lines.append("|" + " No projects found".ljust(width) + "|")

        for i, item in enumerate(visible, start=offset):
            marker = ">" if i == index else " "
            relative_path = item.parent.relative_to(Path.home())

            name = f"{cls.BOLD}{cls.WHITE}{item.name}{cls.RESET}"
            path = f"{cls.DIM}{relative_path}{cls.RESET}"
            pointer = f"{cls.CYAN}{marker}{cls.RESET}"

            lines.append(
                cls.format_row(
                    f" {pointer} {name}",
                    len(f" {marker} {item.name}"),
                )
            )
            lines.append(
                cls.format_row(
                    f"   {path}",
                    len(f"   {relative_path}"),
                )
            )
            lines.append("|" + " ".ljust(width) + "|")

        lines.extend([
            "|" + " j/k: Move  gg/G: First/Last  Enter: Select".ljust(width) + "|",
            "|" + " r: Rescan  q: Quit  Esc: Cancel".ljust(width) + "|",
            "+" + "-" * width + "+",
        ])

        sys.stdout.write("\033[H" + "\r\n".join(lines) + "\r\n")
        sys.stdout.flush()

    @classmethod
    def format_row(cls, content: str, visible_length: int) -> str:
        padding = max(0, cls.WIDTH - visible_length)
        return f"|{content}{' ' * padding}|"
