import pytest

from pydevkit import analyze_text


def test_counts_words_and_sentences():
    result = analyze_text("Hello world. Hello Python!")
    assert result["word_count"] == 4
    assert result["unique_word_count"] == 3
    assert result["sentence_count"] == 2
    assert result["most_common"][0] == ("hello", 2)


def test_empty_text():
    result = analyze_text("")
    assert result["word_count"] == 0
    assert result["average_word_length"] == 0.0
    assert result["most_common"] == []


def test_rejects_non_string():
    with pytest.raises(TypeError):
        analyze_text(123)  # type: ignore[arg-type]
