from persian_text_utils import slugify
from persian_text_utils.spacing import ZWNJ


def test_basic_persian_slug():
    assert slugify("سلام، دنیا!") == "سلام-دنیا"


def test_latin_is_lowercased():
    assert slugify("Hello World") == "hello-world"


def test_zwnj_becomes_word_boundary():
    assert slugify(f"کتاب{ZWNJ}های من") == "کتاب-های-من"


def test_custom_separator():
    assert slugify("سلام دنیا", separator="_") == "سلام_دنیا"


def test_arabic_characters_are_normalized():
    assert slugify("كتاب عربي") == "کتاب-عربی"


def test_diacritics_are_stripped():
    assert slugify("سَلام") == "سلام"


def test_empty_text():
    assert slugify("") == ""


def test_max_length_does_not_cut_mid_word():
    assert slugify("یک دو سه چهار", max_length=8) == "یک-دو-سه"


def test_max_length_backs_off_to_previous_word():
    assert slugify("یک دو سه چهار", max_length=10) == "یک-دو-سه"
