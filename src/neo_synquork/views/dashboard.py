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
            lines.append(
                "|" + f" {marker} {item}".ljust(width)[:width] + "|"
            )

        lines.extend([
            "|" + " ".ljust(width) + "|",
            "+" + "-" * width + "+",
            "|" + " j/k: Move  gg/G: First/Last  Enter: Select".ljust(width) + "|",
            "|" + " q: Quit  Esc: Cancel".ljust(width) + "|",
            "+" + "-" * width + "+",
        ])

        import sys
        sys.stdout.write("\r\n".join(lines) + "\r\n")
        sys.stdout.flush()
