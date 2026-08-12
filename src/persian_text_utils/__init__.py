"""persian-text-utils — ابزارهای سبک پردازش و نرمال‌سازی متن فارسی."""

from .characters import normalize_characters
from .digits import to_english_digits, to_persian_digits

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "normalize_characters",
    "to_english_digits",
    "to_persian_digits",
]
