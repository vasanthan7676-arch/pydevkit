import json

from pydevkit.cli import main


def test_cli_password(capsys):
    assert main(["password", "--length", "20"]) == 0
    assert len(capsys.readouterr().out.strip()) == 20


def test_cli_text(capsys):
    assert main(["text", "Hello world. Hello Python!"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["word_count"] == 4


def test_cli_json_validate_invalid_returns_1(capsys):
    assert main(["json-validate", "{]"]) == 1
    assert "Invalid JSON" in capsys.readouterr().out


def test_cli_organize_dry_run(tmp_path, capsys):
    (tmp_path / "photo.jpg").write_text("x")
    assert main(["organize", str(tmp_path), "--dry-run"]) == 0
    assert "Would move" in capsys.readouterr().out
    assert (tmp_path / "photo.jpg").exists()


def test_cli_duplicates_none(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("unique")
    assert main(["duplicates", str(tmp_path)]) == 0
    assert "No duplicates" in capsys.readouterr().out
