"""Tests for src/preprocess.py. Run with:  python -m pytest"""

from src.preprocess import strip_html, tokenize


def test_tokenize_lowercases_and_splits_on_punctuation():
    assert tokenize("Data Scientist, NYC!") == ["data", "scientist", "nyc"]


def test_tokenize_keeps_numbers():
    assert tokenize("Earn $500 per week in 2024") == ["earn", "500", "per", "week", "in", "2024"]


def test_tokenize_empty_text():
    assert tokenize("") == []


def test_strip_html_removes_tags_but_keeps_text_between_them():
    assert strip_html("<b>Hi</b> there").split() == ["Hi", "there"]


def test_tokenize_ignores_html_tags():
    assert tokenize("<p>Hello <b>World</b></p>") == ["hello", "world"]


def test_tokenize_keeps_plus_signs():
    # C++ and C# are different skills, so keep the symbols.
    assert tokenize("C++ developer") == ["c++", "developer"]
