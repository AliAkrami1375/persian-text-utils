from persian_text_utils import normalize_characters


def test_arabic_yeh_becomes_persian_yeh():
    assert normalize_characters("عربي") == "عربی"


def test_arabic_kaf_becomes_persian_kaf():
    assert normalize_characters("كتاب") == "کتاب"


def test_teh_marbuta_becomes_heh():
    assert normalize_characters("مدرسة") == "مدرسه"


def test_hamza_alef_variants_collapse():
    assert normalize_characters("أحمد") == "احمد"
    assert normalize_characters("إيران") == "ایران"


def test_already_persian_text_is_unchanged():
    text = "کتاب فارسی"
    assert normalize_characters(text) == text
