import pytest

from persian_text_utils import normalize
from persian_text_utils.spacing import ZWNJ


def test_full_pipeline():
    assert normalize("كتاب هاي  قديمي ,  ۱۴۰۴", digits="en") == (
        f"کتاب{ZWNJ}های قدیمی، 1404"
    )


def test_each_stage_can_be_disabled():
    assert normalize("كتاب", characters=False) == "كتاب"


def test_digits_left_alone_by_default():
    assert normalize("۱۴۰۴") == "۱۴۰۴"


def test_digits_to_persian():
    assert normalize("1404", digits="fa") == "۱۴۰۴"


def test_invalid_digits_option_raises():
    with pytest.raises(ValueError):
        normalize("سلام", digits="arabic")


def test_idempotent():
    once = normalize("كتاب هاي  قديمي ,  ۱۴۰۴", digits="en")
    assert normalize(once, digits="en") == once
