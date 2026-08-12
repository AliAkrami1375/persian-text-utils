from persian_text_utils import fix_zwnj, normalize_whitespace
from persian_text_utils.spacing import ZWNJ, ZWSP


def test_mi_prefix_gets_zwnj():
    assert fix_zwnj("می روم") == f"می{ZWNJ}روم"


def test_nemi_prefix_gets_zwnj():
    assert fix_zwnj("نمی خواهم") == f"نمی{ZWNJ}خواهم"


def test_plural_suffix_gets_zwnj():
    assert fix_zwnj("کتاب ها") == f"کتاب{ZWNJ}ها"


def test_superlative_suffix_gets_zwnj():
    assert fix_zwnj("بزرگ ترین") == f"بزرگ{ZWNJ}ترین"


def test_word_ending_in_mi_is_not_treated_as_prefix():
    assert fix_zwnj("قدیمی ها") == f"قدیمی{ZWNJ}ها"


def test_already_correct_text_is_unchanged():
    text = f"می{ZWNJ}روم"
    assert fix_zwnj(text) == text


def test_collapses_repeated_spaces():
    assert normalize_whitespace("سلام   دنیا") == "سلام دنیا"


def test_removes_space_before_punctuation():
    assert normalize_whitespace("سلام دنیا !") == "سلام دنیا!"


def test_adds_space_after_punctuation():
    assert normalize_whitespace("سلام،دنیا") == "سلام، دنیا"


def test_keeps_zwnj_intact():
    assert normalize_whitespace(f"می{ZWNJ}روم") == f"می{ZWNJ}روم"


def test_removes_zero_width_space():
    assert normalize_whitespace(f"سلام{ZWSP}دنیا") == "سلامدنیا"


def test_trims_and_collapses_blank_lines():
    assert normalize_whitespace("  خط اول\n\n\n\nخط دوم  ") == "خط اول\n\nخط دوم"


def test_does_not_split_decimal_numbers():
    assert normalize_whitespace("1,000") == "1,000"
