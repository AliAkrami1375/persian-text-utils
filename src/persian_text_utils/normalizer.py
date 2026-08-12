"""زنجیره‌ی کامل نرمال‌سازی متن فارسی."""

from .characters import normalize_characters
from .diacritics import remove_diacritics
from .digits import to_english_digits, to_persian_digits
from .punctuation import normalize_punctuation
from .spacing import fix_zwnj, normalize_whitespace


def normalize(
    text: str,
    *,
    characters: bool = True,
    diacritics: bool = True,
    punctuation: bool = True,
    zwnj: bool = True,
    whitespace: bool = True,
    digits: str = None,
) -> str:
    """همه‌ی مراحل نرمال‌سازی را به ترتیب درست روی متن اعمال می‌کند.

    :param characters: یکسان‌سازی حروف عربی به فارسی
    :param diacritics: حذف اعراب و کشیدگی
    :param punctuation: یکسان‌سازی علائم نگارشی
    :param zwnj: اصلاح نیم‌فاصله
    :param whitespace: پاک‌سازی فاصله‌ها
    :param digits: ``"en"`` برای ارقام انگلیسی، ``"fa"`` برای فارسی،
        ``None`` یعنی دست نزن.

    >>> normalize("كتاب هاي  قديمي ,  ۱۴۰۴", digits="en")
    'کتاب‌های قدیمی، 1404'
    """
    if digits not in (None, "en", "fa"):
        raise ValueError("digits must be one of None, 'en', 'fa'")

    if characters:
        text = normalize_characters(text)
    if diacritics:
        text = remove_diacritics(text)
    if punctuation:
        text = normalize_punctuation(text)
    if digits == "en":
        text = to_english_digits(text)
    elif digits == "fa":
        text = to_persian_digits(text)
    if zwnj:
        text = fix_zwnj(text)
    if whitespace:
        text = normalize_whitespace(text)
    return text
