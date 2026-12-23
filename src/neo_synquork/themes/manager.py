import os
import sys
import tomllib
from pathlib import Path

from neo_synquork.themes.loader import load_theme


class ThemeManager:
    def __init__(self):
        self.config_dir = (
            Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
            / "neo-synquork"
        )

        self.config_file = self.config_dir / "config.toml"
        self.user_themes = self.config_dir / "themes"

        if getattr(sys, "frozen", False):
            self.bundled_themes = Path(sys._MEIPASS) / "themes"
        else:
            self.bundled_themes = (
                Path(__file__).resolve().parents[3] / "themes"
            )

        self.current = None
        self.available = {}

        self.discover()
        self._restore()

    def discover(self):
        self.available.clear()

        directories = [
            self.bundled_themes,
            self.user_themes,
        ]

        for directory in directories:
            if not directory.is_dir():
                continue

            for path in sorted(directory.glob("*/theme.toml")):
                try:
                    theme = load_theme(path)
                    self.available.setdefault(theme.id, theme)
                except (OSError, ValueError, KeyError, TypeError):
                    continue

        return self.list()

    def list(self):
        return sorted(self.available.values(), key=lambda t: t.name.lower())

    def load(self, theme_id: str):
        if theme_id not in self.available:
            raise ValueError(f"Theme not found: {theme_id}")

        self.current = self.available[theme_id]
        self._save()
        return self.current

    def _restore(self):
        selected = "default"

        try:
            with self.config_file.open("rb") as file:
                config = tomllib.load(file)

            selected = config.get("theme", {}).get("selected", "default")
        except (OSError, tomllib.TOMLDecodeError):
            pass

        self.current = self.available.get(selected)

        if self.current is None:
            self.current = self.available.get("default")

        if self.current is None and self.available:
            self.current = next(iter(self.available.values()))

    def _save(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)

        self.config_file.write_text(
            f'[theme]\nselected = "{self.current.id}"\n',
            encoding="utf-8",
        )
