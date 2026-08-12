import persian_text_utils as ptu


def test_version_is_exposed():
    assert isinstance(ptu.__version__, str)
    assert ptu.__version__.count(".") == 2
