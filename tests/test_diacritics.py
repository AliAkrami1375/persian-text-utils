from persian_text_utils import remove_diacritics
from persian_text_utils.diacritics import TATWEEL


def test_removes_fatha_and_kasra():
    assert remove_diacritics("سَلامِ") == "سلام"


def test_removes_shadda():
    assert remove_diacritics("مُحَمَّد") == "محمد"


def test_removes_tanwin():
    assert remove_diacritics("شکراً") == "شکرا"


def test_removes_tatweel_by_default():
    assert remove_diacritics(f"سلا{TATWEEL}{TATWEEL}م") == "سلام"


def test_keeps_tatweel_when_disabled():
    text = f"سلا{TATWEEL}م"
    assert remove_diacritics(text, remove_tatweel=False) == text


def test_plain_text_is_unchanged():
    assert remove_diacritics("سلام دنیا") == "سلام دنیا"
