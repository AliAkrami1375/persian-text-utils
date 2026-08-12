# persian-text-utils

ابزارهای سبک و بدون وابستگی برای نرمال‌سازی و پردازش متن فارسی.

A lightweight, dependency-free toolkit for normalizing and processing Persian text.

## نصب

```bash
pip install -e .
```

## استفاده

```python
from persian_text_utils import normalize

normalize("كتاب هاي  قديمي ,  ۱۴۰۴", digits="en")
# 'کتاب‌های قدیمی، 1404'
```

هر مرحله را می‌توان جداگانه خاموش کرد:

```python
normalize(text, diacritics=False, punctuation=False)
```

## توابع

| تابع | کار |
|---|---|
| `normalize` | زنجیره‌ی کامل نرمال‌سازی |
| `normalize_characters` | «ي» و «ك» عربی → «ی» و «ک» فارسی |
| `remove_diacritics` | حذف اعراب و کشیدگی |
| `normalize_punctuation` | `,` `?` `;` → `،` `؟` `؛` |
| `fix_zwnj` | اصلاح نیم‌فاصله در «می‌رود»، «کتاب‌ها»، «بزرگ‌ترین» |
| `normalize_whitespace` | پاک‌سازی فاصله‌های تکراری و یونیکدی |
| `to_english_digits` / `to_persian_digits` | تبدیل ارقام |

## تست

```bash
pip install -e ".[dev]"
pytest
```

## مجوز

MIT
