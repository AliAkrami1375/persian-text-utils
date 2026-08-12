"""اصلاح نیم‌فاصله (ZWNJ) و فاصله‌گذاری در متن فارسی.

پیشوند «می/نمی» و پسوندهای رایج مثل «ها»، «تر» و «ترین» باید با نیم‌فاصله
به کلمه بچسبند، نه با فاصله‌ی کامل.

استثنا: بعد از حروف «غیرچسبان» — حروفی که به حرف بعدی نمی‌چسبند — نیم‌فاصله
هیچ اثر بصری ندارد، چون فاصله‌ی ظاهری خودبه‌خود ایجاد می‌شود. در این حالت
گذاشتن نیم‌فاصله فقط یک کاراکتر نامرئی اضافه به متن تحمیل می‌کند و مقایسه و
جست‌وجو را خراب می‌کند. پس «بندرها» درست است و «بندر‌ها» غلط، در حالی که
«کتاب‌ها» حتماً باید نیم‌فاصله داشته باشد.
"""

import re

ZWNJ = "‌"
ZWSP = "​"

_PERSIAN = r"؀-ۿ"

# حروفی که به حرف بعدیِ خود نمی‌چسبند
NON_LEFT_JOINING = "اآأإٱدذرزژوةؤء"

# وندهایی که با نیم‌فاصله به کلمه می‌چسبند (بلندترین اول، تا کامل بگیرد)
_SUFFIX_ALT = "هایی|های|ها|ترین|تری|تر"

_PREFIX_RE = re.compile(rf"(^|[\s{ZWNJ}])(ن?می)\s+(?=[{_PERSIAN}])")

# بعد از حرف غیرچسبان: وند مستقیم می‌چسبد. نیم‌فاصله‌ی از قبل موجود هم
# پاک می‌شود چون آنجا زائد است.
_SUFFIX_NON_JOINING_RE = re.compile(
    rf"(?<=[{NON_LEFT_JOINING}])[\s{ZWNJ}]+({_SUFFIX_ALT})(?![{_PERSIAN}])"
)

# در بقیه‌ی حالت‌ها: فاصله به نیم‌فاصله تبدیل می‌شود
_SUFFIX_RE = re.compile(rf"(?<=[{_PERSIAN}])\s+({_SUFFIX_ALT})(?![{_PERSIAN}])")

# فاصله‌های یونیکدی که باید به فاصله‌ی ساده تبدیل شوند (نیم‌فاصله جزوشان نیست)
_HORIZONTAL_SPACE = r" \t  -   　"
_MULTI_SPACE_RE = re.compile(rf"[{_HORIZONTAL_SPACE}]+")
_SPACE_BEFORE_PUNCT_RE = re.compile(r" +([.,;:!?،؛؟…])")
_MISSING_SPACE_AFTER_PUNCT_RE = re.compile(r"([،؛؟!?:])(?=[^\s\d])")
_TRAILING_SPACE_RE = re.compile(r" +$", re.MULTILINE)
_EXTRA_NEWLINE_RE = re.compile(r"\n{3,}")


def fix_zwnj(text: str) -> str:
    """فاصله‌ی اشتباه پیش/پس از وندهای رایج را به نیم‌فاصله تبدیل می‌کند.

    اگر حرف پایانیِ کلمه غیرچسبان باشد، وند بدون نیم‌فاصله می‌چسبد.

    >>> fix_zwnj("می روم")
    'می‌روم'
    >>> fix_zwnj("کتاب ها")
    'کتاب‌ها'
    >>> fix_zwnj("بندر ها")
    'بندرها'
    """
    text = _PREFIX_RE.sub(rf"\1\2{ZWNJ}", text)
    text = _SUFFIX_NON_JOINING_RE.sub(r"\1", text)
    text = _SUFFIX_RE.sub(rf"{ZWNJ}\1", text)
    return text


def normalize_whitespace(text: str) -> str:
    """فاصله‌های تکراری و یونیکدی را یکدست می‌کند.

    نیم‌فاصله دست‌نخورده می‌ماند؛ فقط فاصله‌های افقی و خطوط خالی اضافی
    پاک‌سازی می‌شوند.

    >>> normalize_whitespace("سلام   دنیا !")
    'سلام دنیا!'
    """
    text = text.replace(ZWSP, "")
    text = _MULTI_SPACE_RE.sub(" ", text)
    text = _SPACE_BEFORE_PUNCT_RE.sub(r"\1", text)
    text = _MISSING_SPACE_AFTER_PUNCT_RE.sub(r"\1 ", text)
    text = _TRAILING_SPACE_RE.sub("", text)
    text = _EXTRA_NEWLINE_RE.sub("\n\n", text)
    return text.strip()
