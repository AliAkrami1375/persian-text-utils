from persian_text_utils import fix_zwnj
from persian_text_utils.spacing import ZWNJ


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
