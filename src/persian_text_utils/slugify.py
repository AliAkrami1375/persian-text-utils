"""ساخت اسلاگ خوانا از متن فارسی برای استفاده در URL."""

from .characters import normalize_characters
from .diacritics import remove_diacritics
from .spacing import ZWNJ
from .tokenize import word_tokenize

DEFAULT_SEPARATOR = "-"


def slugify(text: str, separator: str = DEFAULT_SEPARATOR, max_length: int = None) -> str:
    """متن را به اسلاگ تبدیل می‌کند.

    حروف فارسی حفظ می‌شوند (URLهای مدرن یونیکد را می‌پذیرند)، علائم نگارشی
    حذف و فاصله‌ها با جداکننده جایگزین می‌شوند. نیم‌فاصله هم مرز کلمه
    حساب می‌شود.

    :param max_length: اگر داده شود، اسلاگ بدون بریدنِ وسط کلمه کوتاه می‌شود.

    >>> slugify("سلام، دنیا!")
    'سلام-دنیا'
    >>> slugify("Hello World")
    'hello-world'
    """
    text = normalize_characters(text)
    text = remove_diacritics(text)
    text = text.replace(ZWNJ, " ")

    slug = separator.join(token.lower() for token in word_tokenize(text))

    if max_length is not None and len(slug) > max_length:
        cut = slug[:max_length]
        # اگر دقیقاً وسط یک کلمه بریده‌ایم، تا مرز کلمه‌ی قبلی عقب می‌رویم
        if slug[max_length] != separator and separator in cut:
            cut = cut.rsplit(separator, 1)[0]
        slug = cut.strip(separator)

    return slug
