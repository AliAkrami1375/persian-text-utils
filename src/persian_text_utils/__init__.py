"""persian-text-utils — ابزارهای سبک پردازش و نرمال‌سازی متن فارسی."""

from .characters import normalize_characters
from .detect import contains_persian, detect_direction, rtl_ratio
from .diacritics import remove_diacritics
from .digits import to_english_digits, to_persian_digits
from .normalizer import normalize
from .num2words import number_to_words
from .punctuation import normalize_punctuation
from .slugify import slugify
from .spacing import fix_zwnj, normalize_whitespace
from .tokenize import sentence_split, word_tokenize

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "contains_persian",
    "detect_direction",
    "fix_zwnj",
    "normalize",
    "normalize_characters",
    "normalize_punctuation",
    "normalize_whitespace",
    "number_to_words",
    "remove_diacritics",
    "rtl_ratio",
    "sentence_split",
    "slugify",
    "to_english_digits",
    "to_persian_digits",
    "word_tokenize",
]
