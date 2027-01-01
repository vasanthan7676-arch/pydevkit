"""JSON formatting and validation helpers."""

from __future__ import annotations

import json


def format_json(text: str, indent: int = 2, sort_keys: bool = False) -> str:
    """Pretty-print a JSON string.

    Raises:
        ValueError: if *text* is not valid JSON.

    >>> print(format_json('{"b": 1, "a": 2}', sort_keys=True))
    {
      "a": 2,
      "b": 1
    }
    """
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc.msg} (line {exc.lineno}, column {exc.colno})") from exc
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def validate_json(text: str) -> dict:
    """Check whether *text* is valid JSON without raising.

    Returns a dict with ``valid`` (bool), ``error`` (str or None) and,
    when valid, the parsed ``data``.
    """
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        return {
            "valid": False,
            "error": f"{exc.msg} (line {exc.lineno}, column {exc.colno})",
            "data": None,
        }
    return {"valid": True, "error": None, "data": data}
