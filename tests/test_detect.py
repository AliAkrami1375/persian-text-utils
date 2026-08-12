from persian_text_utils import contains_persian, detect_direction, rtl_ratio
from persian_text_utils.detect import LTR, RTL


def test_detects_persian_letters():
    assert contains_persian("گل") is True


def test_arabic_only_text_has_no_persian_letters():
    assert contains_persian("كتاب") is False


def test_latin_text_has_no_persian_letters():
    assert contains_persian("hello") is False


def test_rtl_direction():
    assert detect_direction("سلام دنیا") == RTL


def test_ltr_direction():
    assert detect_direction("hello world") == LTR


def test_empty_text_defaults_to_ltr():
    assert detect_direction("") == LTR


def test_ratio_is_zero_without_letters():
    assert rtl_ratio("123 !!!") == 0.0


def test_ratio_is_one_for_pure_persian():
    assert rtl_ratio("سلام") == 1.0


def test_mixed_text_uses_majority():
    assert detect_direction("سلام دنیای زیبا hello") == RTL
