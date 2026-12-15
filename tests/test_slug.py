import pytest

from textkit.slug import slugify


def test_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_collapse_and_trim():
    assert slugify("  Hello --  Wide   World!  ") == "hello-wide-world"


def test_non_ascii_collapses():
    assert slugify("caf\u00e9 au lait") == "caf-au-lait"


def test_empty_results():
    assert slugify("") == ""
    assert slugify("!!!") == ""


@pytest.mark.parametrize("bad", [None, 5, b"abc", ["a"]])
def test_non_str_raises_type_error(bad):
    with pytest.raises(TypeError):
        slugify(bad)
