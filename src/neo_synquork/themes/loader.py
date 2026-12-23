import tomllib
from pathlib import Path

from neo_synquork.themes.models import Theme


def load_theme(path: Path) -> Theme:
    with path.open("rb") as file:
        data = tomllib.load(file)

    metadata = data["theme"]

    return Theme(
        id=metadata["id"],
        name=metadata["name"],
        version=metadata.get("version", "1.0.0"),
        colors=data["colors"],
        symbols=data.get("symbols", {}),
    )
