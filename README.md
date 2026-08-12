# persian-text-utils

[![CI](https://github.com/AliAkrami1375/persian-text-utils/actions/workflows/ci.yml/badge.svg)](https://github.com/AliAkrami1375/persian-text-utils/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)

ابزارهای سبک و بدون وابستگی برای نرمال‌سازی و پردازش متن فارسی.

A lightweight, dependency-free toolkit for normalizing and processing Persian text.
No third-party dependencies — only the Python standard library.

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

## خط فرمان

```bash
ptu normalize "كتاب هاي قديمي"      # کتاب‌های قدیمی
ptu slugify "سلام، دنیا!"            # سلام-دنیا
ptu num2words 1404                   # هزار و چهارصد و چهار
ptu tokenize "سلام. خوبی؟" --sentences
echo "متن" | ptu normalize           # از ورودی استاندارد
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
| `word_tokenize` / `sentence_split` | تقسیم به کلمه و جمله |
| `number_to_words` | ۱۴۰۴ → «هزار و چهارصد و چهار» |
| `slugify` | «سلام، دنیا!» → `سلام-دنیا` |
| `detect_direction` / `rtl_ratio` / `contains_persian` | تشخیص جهت متن |

## تست

```bash
pip install -e ".[dev]"
pytest
```

## مجوز

MIT — به [LICENSE](LICENSE) نگاه کنید.
