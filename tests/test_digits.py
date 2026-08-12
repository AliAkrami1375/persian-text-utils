from persian_text_utils import to_english_digits


def test_converts_persian_digits():
    assert to_english_digits("۱۴۰۴") == "1404"


def test_converts_arabic_digits():
    assert to_english_digits("٢٠٢٦") == "2026"


def test_leaves_other_characters_untouched():
    assert to_english_digits("سال ۱۴۰۴ بود") == "سال 1404 بود"


def test_empty_string():
    assert to_english_digits("") == ""
