from dataclasses import dataclass, field
import re


COLOR_PATTERN = re.compile(r"^#[0-9a-fA-F]{6}$")


@dataclass(frozen=True)
class Theme:
    id: str
    name: str
    version: str
    colors: dict[str, str] = field(default_factory=dict)
    symbols: dict[str, str] = field(default_factory=dict)

    def __post_init__(self):
        for name, value in self.colors.items():
            if not COLOR_PATTERN.fullmatch(value):
                raise ValueError(
                    f"Invalid color '{value}' for '{name}'"
                )

    def fg(self, color: str, text: str) -> str:
        value = self.colors[color].lstrip("#")
        red, green, blue = (
            int(value[i:i + 2], 16)
            for i in (0, 2, 4)
        )

        return f"\033[38;2;{red};{green};{blue}m{text}\033[0m"

    def bg(self, color: str, text: str) -> str:
        value = self.colors[color].lstrip("#")
        red, green, blue = (
            int(value[i:i + 2], 16)
            for i in (0, 2, 4)
        )

        return f"\033[48;2;{red};{green};{blue}m{text}\033[0m"
