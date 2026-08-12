"""یکسان‌سازی علائم نگارشی به شکل استاندارد فارسی."""

import re

PUNCTUATION_MAP = {
    ";": "؛",
    "?": "؟",
    "%": "٪",
}

_SIMPLE_RE = re.compile("|".join(re.escape(k) for k in PUNCTUATION_MAP))

# ویرگول انگلیسی فقط وقتی جداکننده‌ی هزارگان نیست تبدیل می‌شود
_COMMA_RE = re.compile(r"(?<!\d),(?!\d)")

_ELLIPSIS_RE = re.compile(r"\.{3,}")
_REPEATED_RE = re.compile(r"([؟!])\1+")


def normalize_punctuation(text: str) -> str:
    """علائم نگارشی انگلیسی را به معادل فارسی تبدیل می‌کند.

    ویرگولِ داخل اعداد (مثل ``1,000``) دست‌نخورده می‌ماند.

    >>> normalize_punctuation("سلام, حالت چطور?")
    'سلام، حالت چطور؟'
    """
    text = _ELLIPSIS_RE.sub("…", text)
    text = _COMMA_RE.sub("،", text)
    text = _SIMPLE_RE.sub(lambda m: PUNCTUATION_MAP[m.group()], text)
    text = _REPEATED_RE.sub(r"\1", text)
    return text
