from pathlib import Path


class Dashboard:
    WIDTH = 54

    @classmethod
    def render(cls, items: list[str], index: int) -> None:
        width = cls.WIDTH

        lines = [
            "+" + "-" * width + "+",
            "|" + " NEO-SYNQUORK".ljust(width) + "|",
            "|" + " Vim-style project navigator".ljust(width) + "|",
            "+" + "-" * width + "+",
            "|" + " PROJECTS".ljust(width) + "|",
            "|" + " ".ljust(width) + "|",
        ]

        for i, item in enumerate(items):
            marker = ">" if i == index else " "
            relative_path = item.parent.relative_to(Path.home())
            label = f"{item.name}  [{relative_path}]"
            lines.append("|" + f" {marker} {label}".ljust(width)[:width] + "|")

        lines.extend([
            "|" + " ".ljust(width) + "|",
            "|" + " j/k: Move  gg/G: First/Last  Enter: Select".ljust(width) + "|",
            "|" + " r: Rescan  q: Quit  Esc: Cancel".ljust(width) + "|",
            "+" + "-" * width + "+",
        ])

        import sys
        sys.stdout.write("\r\n".join(lines) + "\r\n")
        sys.stdout.flush()
