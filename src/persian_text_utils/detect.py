"""تشخیص جهت متن و حضور حروف فارسی."""

import re

RTL = "rtl"
LTR = "ltr"

# بلوک‌های یونیکد راست‌به‌چپ: عربی/فارسی، عبری، سریانی و شکل‌های نمایشی
_RTL_RE = re.compile(r"[֐-׿؀-ۿܐ-ݏࢠ-ࣿﭐ-﷿ﹰ-﻿]")

# حروف لاتین (شامل حروف مصوت‌دار اروپایی)
_LTR_RE = re.compile(r"[A-Za-zÀ-ɏ]")

# حروف مخصوص فارسی که در عربی نیستند
_PERSIAN_ONLY_RE = re.compile(r"[پچژگکی]")


def contains_persian(text: str) -> bool:
    """آیا متن دست‌کم یک حرف مخصوص فارسی دارد؟

    >>> contains_persian("گل")
    True
    >>> contains_persian("hello")
    False
    """
    return bool(_PERSIAN_ONLY_RE.search(text))


def rtl_ratio(text: str) -> float:
    """نسبت حروف راست‌به‌چپ به کل حروف متن (بین ۰ و ۱).

    اگر متن هیچ حرفی نداشته باشد ۰ برمی‌گرداند.
    """
    rtl = len(_RTL_RE.findall(text))
    ltr = len(_LTR_RE.findall(text))
    total = rtl + ltr
    if not total:
        return 0.0
    return rtl / total


def detect_direction(text: str) -> str:
    """جهت غالب متن را برمی‌گرداند: ``"rtl"`` یا ``"ltr"``.

    در حالت تساوی یا نبودِ حرف، ``"ltr"`` برگردانده می‌شود.

    >>> detect_direction("سلام دنیا")
    'rtl'
    >>> detect_direction("hello world")
    'ltr'
    """
    return RTL if rtl_ratio(text) > 0.5 else LTR
