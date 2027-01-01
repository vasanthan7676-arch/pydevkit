import pytest

from pydevkit import format_json, validate_json


def test_format_json_pretty_prints_and_sorts():
    output = format_json('{"b": 1, "a": 2}', sort_keys=True)
    assert output == '{\n  "a": 2,\n  "b": 1\n}'


def test_format_json_invalid_raises_value_error():
    with pytest.raises(ValueError, match="Invalid JSON"):
        format_json("{not json}")


def test_validate_json_valid():
    result = validate_json("[1, 2, 3]")
    assert result["valid"] is True
    assert result["data"] == [1, 2, 3]
    assert result["error"] is None


def test_validate_json_invalid_reports_position():
    result = validate_json("{]")
    assert result["valid"] is False
    assert "line 1" in result["error"]
    assert result["data"] is None
