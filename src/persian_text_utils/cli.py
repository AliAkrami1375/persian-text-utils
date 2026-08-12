"""رابط خط فرمان persian-text-utils."""

import argparse
import sys

from . import __version__
from .normalizer import normalize
from .num2words import number_to_words
from .slugify import slugify
from .tokenize import sentence_split, word_tokenize


def _read_text(value: str) -> str:
    """متن را از آرگومان می‌گیرد، وگرنه از ورودی استاندارد می‌خواند."""
    if value is not None:
        return value
    return sys.stdin.read()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ptu", description="ابزار خط فرمان پردازش متن فارسی"
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_normalize = sub.add_parser("normalize", help="نرمال‌سازی کامل متن")
    p_normalize.add_argument("text", nargs="?", help="متن ورودی (پیش‌فرض: stdin)")
    p_normalize.add_argument("--digits", choices=["en", "fa"], default=None)

    p_slugify = sub.add_parser("slugify", help="ساخت اسلاگ از متن")
    p_slugify.add_argument("text", nargs="?")
    p_slugify.add_argument("--separator", default="-")

    p_num = sub.add_parser("num2words", help="نوشتن عدد به حروف")
    p_num.add_argument("number")

    p_tokenize = sub.add_parser("tokenize", help="تقسیم متن به کلمه یا جمله")
    p_tokenize.add_argument("text", nargs="?")
    p_tokenize.add_argument(
        "--sentences", action="store_true", help="به‌جای کلمه، جمله جدا کن"
    )

    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "normalize":
        print(normalize(_read_text(args.text), digits=args.digits))
    elif args.command == "slugify":
        print(slugify(_read_text(args.text), separator=args.separator))
    elif args.command == "num2words":
        print(number_to_words(args.number))
    elif args.command == "tokenize":
        text = _read_text(args.text)
        items = sentence_split(text) if args.sentences else word_tokenize(text)
        for item in items:
            print(item)

    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
