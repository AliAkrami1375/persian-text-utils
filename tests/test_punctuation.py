from persian_text_utils import normalize_punctuation


def test_converts_comma():
    assert normalize_punctuation("سلام, دنیا") == "سلام، دنیا"


def test_converts_question_mark():
    assert normalize_punctuation("چطوری?") == "چطوری؟"


def test_converts_semicolon():
    assert normalize_punctuation("اول; دوم") == "اول؛ دوم"


def test_converts_percent_sign():
    assert normalize_punctuation("۵۰%") == "۵۰٪"


def test_thousands_separator_is_preserved():
    assert normalize_punctuation("1,000,000") == "1,000,000"


def test_collapses_ellipsis():
    assert normalize_punctuation("خب.....") == "خب…"


def test_collapses_repeated_marks():
    assert normalize_punctuation("چی؟؟؟") == "چی؟"


def test_already_persian_punctuation_unchanged():
    text = "سلام، دنیا؟"
    assert normalize_punctuation(text) == text
