"""Find duplicate files by content hash."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from pathlib import Path

_CHUNK_SIZE = 64 * 1024


def file_hash(path: str | Path) -> str:
    """Return the SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(_CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(directory: str | Path, recursive: bool = True) -> dict[str, list[str]]:
    """Return groups of duplicate files under *directory*.

    Files are first grouped by size (cheap) and only same-size files are
    hashed, so large unique files are never read.

    Returns:
        Mapping of SHA-256 hash -> sorted list of file paths, containing
        only hashes shared by two or more files.
    """
    root = Path(directory)
    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    by_size: dict[int, list[Path]] = defaultdict(list)
    candidates = root.rglob("*") if recursive else root.iterdir()
    for item in candidates:
        if item.is_file() and not item.is_symlink():
            by_size[item.stat().st_size].append(item)

    by_hash: dict[str, list[str]] = defaultdict(list)
    for same_size in by_size.values():
        if len(same_size) < 2:
            continue
        for item in same_size:
            by_hash[file_hash(item)].append(str(item))

    return {
        digest: sorted(paths)
        for digest, paths in sorted(by_hash.items())
        if len(paths) > 1
    }
