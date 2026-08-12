from persian_text_utils import word_tokenize
from persian_text_utils.spacing import ZWNJ


def test_splits_on_spaces():
    assert word_tokenize("سلام دنیا") == ["سلام", "دنیا"]


def test_drops_punctuation():
    assert word_tokenize("سلام، دنیا!") == ["سلام", "دنیا"]


def test_zwnj_word_stays_one_token():
    assert word_tokenize(f"کتاب{ZWNJ}های من") == [f"کتاب{ZWNJ}های", "من"]


def test_handles_digits_and_latin():
    assert word_tokenize("سال ۱۴۰۴ و Python 3") == ["سال", "۱۴۰۴", "و", "Python", "3"]


def test_empty_text_gives_empty_list():
    assert word_tokenize("") == []


def test_only_punctuation_gives_empty_list():
    assert word_tokenize("!!!،،،") == []
