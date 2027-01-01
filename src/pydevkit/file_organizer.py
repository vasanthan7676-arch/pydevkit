"""Organize files in a folder into category sub-folders by extension."""

from __future__ import annotations

import shutil
from pathlib import Path

CATEGORIES: dict[str, set[str]] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".ogg", ".flac", ".m4a"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".bz2", ".xz", ".7z", ".rar"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".java", ".c", ".cpp"},
}


def category_for(path: Path) -> str:
    """Return the category folder name for a file, or ``"Other"``."""
    suffix = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Other"


def _unique_destination(destination: Path) -> Path:
    """Return *destination*, or ``name (1).ext`` style variant if it exists."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem} ({counter}){destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organize_files(directory: str | Path, dry_run: bool = False) -> list[dict]:
    """Move top-level files in *directory* into category sub-folders.

    Sub-directories are left untouched. Existing files are never
    overwritten — a ``(1)``, ``(2)`` … suffix is added on collision.

    Args:
        directory: Folder to organize.
        dry_run: When True, report what would happen without moving anything.

    Returns:
        A list of ``{"source": ..., "destination": ..., "category": ...}``
        dicts describing each (planned or completed) move.
    """
    root = Path(directory)
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    moves: list[dict] = []
    for item in sorted(root.iterdir()):
        if not item.is_file():
            continue
        category = category_for(item)
        destination = _unique_destination(root / category / item.name)
        moves.append(
            {"source": str(item), "destination": str(destination), "category": category}
        )
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(destination))
    return moves
