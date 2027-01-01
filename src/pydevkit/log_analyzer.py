"""Simple log-file analysis: level counts and error extraction."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

LEVELS = ("DEBUG", "INFO", "WARNING", "WARN", "ERROR", "CRITICAL", "FATAL")
_LEVEL_RE = re.compile(r"\b(" + "|".join(LEVELS) + r")\b", re.IGNORECASE)
_NORMALIZE = {"WARN": "WARNING", "FATAL": "CRITICAL"}


def analyze_log_text(text: str, top_errors: int = 5) -> dict:
    """Analyze log content already loaded as a string."""
    lines = [line for line in text.splitlines() if line.strip()]
    counts: Counter[str] = Counter()
    errors: list[str] = []

    for line in lines:
        match = _LEVEL_RE.search(line)
        if not match:
            counts["UNKNOWN"] += 1
            continue
        level = _NORMALIZE.get(match.group(1).upper(), match.group(1).upper())
        counts[level] += 1
        if level in ("ERROR", "CRITICAL"):
            errors.append(line.strip())

    # Most frequent error messages, with timestamps/numbers left as-is.
    common_errors = Counter(errors).most_common(max(top_errors, 0))

    return {
        "total_lines": len(lines),
        "level_counts": dict(counts),
        "error_count": counts.get("ERROR", 0) + counts.get("CRITICAL", 0),
        "errors": errors,
        "most_common_errors": common_errors,
    }


def analyze_log(path: str | Path, top_errors: int = 5) -> dict:
    """Analyze a log file at *path*.

    Undecodable bytes are replaced rather than raising, so partially
    corrupted logs can still be inspected.
    """
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return analyze_log_text(text, top_errors=top_errors)
