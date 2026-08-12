import pytest

from persian_text_utils import number_to_words
from persian_text_utils.num2words import MAX_SUPPORTED


@pytest.mark.parametrize(
    "number,expected",
    [
        (0, "صفر"),
        (1, "یک"),
        (9, "نه"),
        (10, "ده"),
        (15, "پانزده"),
        (20, "بیست"),
        (21, "بیست و یک"),
        (100, "صد"),
        (110, "صد و ده"),
        (404, "چهارصد و چهار"),
        (999, "نهصد و نود و نه"),
        (1000, "هزار"),
        (1404, "هزار و چهارصد و چهار"),
        (1_000_000, "یک میلیون"),
        (2_000_500, "دو میلیون و پانصد"),
    ],
)
def test_known_numbers(number, expected):
    assert number_to_words(number) == expected


def test_negative_numbers():
    assert number_to_words(-5) == "منفی پنج"


def test_accepts_persian_digit_string():
    assert number_to_words("۱۴۰۴") == "هزار و چهارصد و چهار"


def test_accepts_english_digit_string():
    assert number_to_words("21") == "بیست و یک"


def test_too_large_raises():
    with pytest.raises(ValueError):
        number_to_words(MAX_SUPPORTED + 1)
