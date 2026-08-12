"""اصلاح نیم‌فاصله (ZWNJ) در متن فارسی.

پیشوند «می/نمی» و پسوندهای رایج مثل «ها»، «تر» و «ترین» باید با نیم‌فاصله
به کلمه بچسبند، نه با فاصله‌ی کامل.
"""

import re

ZWNJ = "‌"

_PERSIAN = r"؀-ۿ"

_PREFIX_RE = re.compile(rf"(^|[\s{ZWNJ}])(ن?می)\s+(?=[{_PERSIAN}])")

_SUFFIX_RE = re.compile(
    rf"(?<=[{_PERSIAN}])\s+(هایی|های|ها|ترین|تری|تر)(?![{_PERSIAN}])"
)


def fix_zwnj(text: str) -> str:
    """فاصله‌ی اشتباه پیش/پس از وندهای رایج را به نیم‌فاصله تبدیل می‌کند.

    >>> fix_zwnj("می روم")
    'می‌روم'
    >>> fix_zwnj("کتاب ها")
    'کتاب‌ها'
    """
    text = _PREFIX_RE.sub(rf"\1\2{ZWNJ}", text)
    text = _SUFFIX_RE.sub(rf"{ZWNJ}\1", text)
    return text
