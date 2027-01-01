import pytest

from pydevkit import organize_files


def test_organizes_by_category(tmp_path):
    (tmp_path / "photo.jpg").write_text("x")
    (tmp_path / "notes.txt").write_text("x")
    (tmp_path / "song.mp3").write_text("x")
    (tmp_path / "mystery.xyz").write_text("x")
    sub = tmp_path / "keep"
    sub.mkdir()
    (sub / "inner.txt").write_text("x")

    moves = organize_files(tmp_path)

    assert len(moves) == 4
    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Documents" / "notes.txt").exists()
    assert (tmp_path / "Audio" / "song.mp3").exists()
    assert (tmp_path / "Other" / "mystery.xyz").exists()
    # Sub-directories are untouched.
    assert (sub / "inner.txt").exists()


def test_dry_run_moves_nothing(tmp_path):
    (tmp_path / "photo.png").write_text("x")
    moves = organize_files(tmp_path, dry_run=True)
    assert len(moves) == 1
    assert (tmp_path / "photo.png").exists()
    assert not (tmp_path / "Images").exists()


def test_never_overwrites(tmp_path):
    images = tmp_path / "Images"
    images.mkdir()
    (images / "photo.jpg").write_text("original")
    (tmp_path / "photo.jpg").write_text("new")

    organize_files(tmp_path)

    assert (images / "photo.jpg").read_text() == "original"
    assert (images / "photo (1).jpg").read_text() == "new"


def test_missing_directory_raises(tmp_path):
    with pytest.raises(NotADirectoryError):
        organize_files(tmp_path / "nope")
