"""حذف اعراب و کشیدگی از متن فارسی و عربی.

اعراب (فتحه، کسره، ضمه، تشدید و …) در متن فارسی معمولاً اختیاری است و برای
جست‌وجو و مقایسه باید حذف شود. کشیدگی (تطویل) هم صرفاً تزئینی است.
"""

import re

# اعراب و علائم ترکیبی عربی
_DIACRITICS_RE = re.compile(r"[ً-ٰٟۖ-ۭ]")

# کشیدگی / تطویل
TATWEEL = "ـ"
_TATWEEL_RE = re.compile(r"ـ+")


def remove_diacritics(text: str, remove_tatweel: bool = True) -> str:
    """اعراب را از متن حذف می‌کند.

    :param remove_tatweel: اگر ``True`` باشد کشیدگی هم حذف می‌شود.

    >>> remove_diacritics("سَلام")
    'سلام'
    """
    text = _DIACRITICS_RE.sub("", text)
    if remove_tatweel:
        text = _TATWEEL_RE.sub("", text)
    return text
