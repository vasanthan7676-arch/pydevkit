"""Text analysis helpers."""

from __future__ import annotations

import re
from collections import Counter

_WORD_RE = re.compile(r"[A-Za-z0-9']+")
_SENTENCE_RE = re.compile(r"[.!?]+")


def analyze_text(text: str, top_words: int = 5) -> dict:
    """Return simple statistics about *text*.

    >>> result = analyze_text("Hello world. Hello Python!")
    >>> result["word_count"]
    4
    >>> result["most_common"][0]
    ('hello', 2)
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    words = _WORD_RE.findall(text.lower())
    sentences = [s for s in _SENTENCE_RE.split(text) if s.strip()]
    lines = text.splitlines() if text else []
    word_count = len(words)
    total_word_chars = sum(len(word) for word in words)

    return {
        "character_count": len(text),
        "character_count_no_spaces": len(text.replace(" ", "").replace("\n", "").replace("\t", "")),
        "word_count": word_count,
        "unique_word_count": len(set(words)),
        "sentence_count": len(sentences),
        "line_count": len(lines),
        "average_word_length": round(total_word_chars / word_count, 2) if word_count else 0.0,
        # Average adult reading speed is roughly 200 words per minute.
        "reading_time_minutes": round(word_count / 200, 2),
        "most_common": Counter(words).most_common(max(top_words, 0)),
    }
