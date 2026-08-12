"""تبدیل عدد به حروف فارسی."""

from .digits import to_english_digits

ONES = ["", "یک", "دو", "سه", "چهار", "پنج", "شش", "هفت", "هشت", "نه"]
TEENS = [
    "ده",
    "یازده",
    "دوازده",
    "سیزده",
    "چهارده",
    "پانزده",
    "شانزده",
    "هفده",
    "هجده",
    "نوزده",
]
TENS = ["", "", "بیست", "سی", "چهل", "پنجاه", "شصت", "هفتاد", "هشتاد", "نود"]
HUNDREDS = [
    "",
    "صد",
    "دویست",
    "سیصد",
    "چهارصد",
    "پانصد",
    "ششصد",
    "هفتصد",
    "هشتصد",
    "نهصد",
]
SCALES = ["", "هزار", "میلیون", "میلیارد", "بیلیون"]

SEPARATOR = " و "
ZERO = "صفر"
NEGATIVE = "منفی"

MAX_SUPPORTED = 1000 ** len(SCALES) - 1


def _three_digits(number: int) -> str:
    """گروه سه‌رقمی (۱ تا ۹۹۹) را به حروف تبدیل می‌کند."""
    parts = []
    hundreds, remainder = divmod(number, 100)
    if hundreds:
        parts.append(HUNDREDS[hundreds])
    if remainder:
        if remainder < 10:
            parts.append(ONES[remainder])
        elif remainder < 20:
            parts.append(TEENS[remainder - 10])
        else:
            tens, ones = divmod(remainder, 10)
            parts.append(TENS[tens])
            if ones:
                parts.append(ONES[ones])
    return SEPARATOR.join(parts)


def number_to_words(number) -> str:
    """عدد را به حروف فارسی می‌نویسد.

    ورودی می‌تواند ``int`` یا رشته‌ای با ارقام فارسی/انگلیسی باشد.

    >>> number_to_words(1404)
    'هزار و چهارصد و چهار'
    >>> number_to_words(21)
    'بیست و یک'
    """
    if isinstance(number, str):
        number = int(to_english_digits(number).strip())

    if number == 0:
        return ZERO
    if number < 0:
        return f"{NEGATIVE} {number_to_words(-number)}"
    if number > MAX_SUPPORTED:
        raise ValueError(f"number too large, max is {MAX_SUPPORTED}")

    groups = []
    while number:
        number, group = divmod(number, 1000)
        groups.append(group)

    parts = []
    for index in range(len(groups) - 1, -1, -1):
        group = groups[index]
        if not group:
            continue
        words = _three_digits(group)
        if index:
            # «هزار» بدون «یک» نوشته می‌شود، ولی «یک میلیون» با «یک»
            if group == 1 and index == 1:
                words = SCALES[index]
            else:
                words = f"{words} {SCALES[index]}"
        parts.append(words)

    return SEPARATOR.join(parts)
