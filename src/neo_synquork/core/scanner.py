import os
from pathlib import Path


EXCLUDED_DIRS = {
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".tox",
    ".npm",
    ".cargo",
    ".rustup",
    ".gradle",
    ".next",
    ".build",
    "dist",
    "build",
}


def scan_projects(root: Path | None = None) -> list[Path]:
    root = (root or Path.home()).expanduser().resolve()
    projects = []

    for current, dirs, files in os.walk(
        root,
        topdown=True,
        followlinks=False,
        onerror=lambda _: None,
    ):
        current_path = Path(current)

        if ".git" in dirs or ".git" in files:
            projects.append(current_path)
            dirs.clear()
            continue

        dirs[:] = [
            directory
            for directory in dirs
            if not directory.startswith(".")
            and directory not in EXCLUDED_DIRS
        ]

    return sorted(projects, key=lambda path: str(path).casefold())
