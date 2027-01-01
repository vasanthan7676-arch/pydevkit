import pytest

from pydevkit import find_duplicates


def test_finds_identical_files(tmp_path):
    (tmp_path / "a.txt").write_text("same content")
    (tmp_path / "b.txt").write_text("same content")
    (tmp_path / "c.txt").write_text("different!")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "d.txt").write_text("same content")

    groups = find_duplicates(tmp_path)

    assert len(groups) == 1
    (paths,) = groups.values()
    assert len(paths) == 3


def test_same_size_different_content_is_not_duplicate(tmp_path):
    (tmp_path / "a.txt").write_text("aaaa")
    (tmp_path / "b.txt").write_text("bbbb")
    assert find_duplicates(tmp_path) == {}


def test_non_recursive(tmp_path):
    (tmp_path / "a.txt").write_text("same")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "b.txt").write_text("same")
    assert find_duplicates(tmp_path, recursive=False) == {}


def test_missing_directory_raises(tmp_path):
    with pytest.raises(NotADirectoryError):
        find_duplicates(tmp_path / "nope")
