import pytest

from persian_text_utils import fix_zwnj, normalize_whitespace
from persian_text_utils.spacing import NON_LEFT_JOINING, ZWNJ, ZWSP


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


# --- حروف غیرچسبان -----------------------------------------------------------
# بعد از این حروف نیم‌فاصله اثر بصری ندارد، پس نباید اضافه شود.


@pytest.mark.parametrize(
    "text,expected",
    [
        ("بندر ها", "بندرها"),  # ر
        ("دانشجو ها", "دانشجوها"),  # و
        ("مداد ها", "مدادها"),  # د
        ("مرز ها", "مرزها"),  # ز
        ("کژ ها", "کژها"),  # ژ
        ("استاد ها", "استادها"),  # د
        ("غذا ها", "غذاها"),  # ا
    ],
)
def test_no_zwnj_after_non_left_joining_letters(text, expected):
    assert fix_zwnj(text) == expected


def test_existing_redundant_zwnj_is_removed():
    assert fix_zwnj(f"بندر{ZWNJ}ها") == "بندرها"


def test_comparative_suffix_after_non_joining_letter():
    assert fix_zwnj("دور تر") == "دورتر"


def test_joining_letters_still_get_zwnj():
    assert fix_zwnj("خانه ها") == f"خانه{ZWNJ}ها"
    assert fix_zwnj("کتاب های من") == f"کتاب{ZWNJ}های من"


def test_every_listed_letter_is_treated_as_non_joining():
    for letter in NON_LEFT_JOINING:
        assert fix_zwnj(f"با{letter} ها") == f"با{letter}ها"


# --- فاصله‌ها ----------------------------------------------------------------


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
