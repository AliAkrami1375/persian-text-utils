"""تبدیل ارقام میان الفبای فارسی، عربی و انگلیسی."""

PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
ENGLISH_DIGITS = "0123456789"

_TO_ENGLISH = {ord(c): ENGLISH_DIGITS[i] for i, c in enumerate(PERSIAN_DIGITS)}
_TO_ENGLISH.update({ord(c): ENGLISH_DIGITS[i] for i, c in enumerate(ARABIC_DIGITS)})

_TO_PERSIAN = {ord(c): PERSIAN_DIGITS[i] for i, c in enumerate(ENGLISH_DIGITS)}
_TO_PERSIAN.update({ord(c): PERSIAN_DIGITS[i] for i, c in enumerate(ARABIC_DIGITS)})


def to_english_digits(text: str) -> str:
    """ارقام فارسی و عربی را به ارقام انگلیسی تبدیل می‌کند.

    >>> to_english_digits("سال ۱۴۰۴")
    'سال 1404'
    """
    return text.translate(_TO_ENGLISH)


def to_persian_digits(text: str) -> str:
    """ارقام انگلیسی و عربی را به ارقام فارسی تبدیل می‌کند.

    >>> to_persian_digits("سال 1404")
    'سال ۱۴۰۴'
    """
    return text.translate(_TO_PERSIAN)
