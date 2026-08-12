"""تقسیم متن فارسی به واحدهای کوچک‌تر."""

import re

from .spacing import ZWNJ

# ``\w`` در پایتون ۳ یونیکد-آگاه است و حروف و ارقام فارسی را می‌گیرد ولی
# علائم نگارشی («،» «؟» «؛») را نه. اعراب چون رده‌ی Mn دارند جدا اضافه شده‌اند.
_WORD_CHAR = r"[\wً-ْٰ]"

# کلمه = دنباله‌ای از حروف که ممکن است با نیم‌فاصله به هم وصل شده باشند
_WORD_RE = re.compile(rf"{_WORD_CHAR}+(?:{ZWNJ}{_WORD_CHAR}+)*")

SENTENCE_ENDINGS = ".!?؟…"

# فقط وقتی می‌شکنیم که بعد از علامت پایانی فاصله یا خط جدید باشد؛ این‌طور
# اعداد اعشاری مثل «۳.۱۴» سالم می‌مانند.
_SENTENCE_RE = re.compile(rf"(?<=[{re.escape(SENTENCE_ENDINGS)}])\s+|\n+")


def word_tokenize(text: str) -> list:
    """متن را به فهرست کلمات تقسیم می‌کند.

    کلماتی که با نیم‌فاصله ساخته شده‌اند (مثل «کتاب‌های») یک واحد شمرده
    می‌شوند و علائم نگارشی حذف می‌شوند.

    >>> word_tokenize("سلام، دنیا!")
    ['سلام', 'دنیا']
    """
    return _WORD_RE.findall(text)


def sentence_split(text: str) -> list:
    """متن را به فهرست جمله‌ها تقسیم می‌کند.

    >>> sentence_split("سلام. حالت چطور؟")
    ['سلام.', 'حالت چطور؟']
    """
    text = text.strip()
    if not text:
        return []
    return [part.strip() for part in _SENTENCE_RE.split(text) if part.strip()]
