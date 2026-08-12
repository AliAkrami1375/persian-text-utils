import pytest

from persian_text_utils.cli import main


def test_normalize_command(capsys):
    assert main(["normalize", "كتاب هاي قديمي"]) == 0
    assert capsys.readouterr().out.strip() == "کتاب‌های قدیمی"


def test_normalize_with_digits_option(capsys):
    main(["normalize", "سال ۱۴۰۴", "--digits", "en"])
    assert capsys.readouterr().out.strip() == "سال 1404"


def test_slugify_command(capsys):
    main(["slugify", "سلام، دنیا!"])
    assert capsys.readouterr().out.strip() == "سلام-دنیا"


def test_slugify_with_custom_separator(capsys):
    main(["slugify", "سلام دنیا", "--separator", "_"])
    assert capsys.readouterr().out.strip() == "سلام_دنیا"


def test_num2words_command(capsys):
    main(["num2words", "1404"])
    assert capsys.readouterr().out.strip() == "هزار و چهارصد و چهار"


def test_tokenize_words(capsys):
    main(["tokenize", "سلام دنیا"])
    assert capsys.readouterr().out.split() == ["سلام", "دنیا"]


def test_tokenize_sentences(capsys):
    main(["tokenize", "سلام. خوبی؟", "--sentences"])
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == ["سلام.", "خوبی؟"]


def test_reads_stdin_when_no_text(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", __import__("io").StringIO("كتاب"))
    main(["normalize"])
    assert capsys.readouterr().out.strip() == "کتاب"


def test_missing_command_exits():
    with pytest.raises(SystemExit):
        main([])
