import pytest

from textkit.count import wordcount


def test_words_and_punctuation():
    assert wordcount("one two three") == 3
    assert wordcount("it's a dog-eared book") == 4


def test_extra_whitespace_ignored():
    assert wordcount("  a\tb\n\nc  ") == 3


def test_empty_and_blank():
    assert wordcount("") == 0
    assert wordcount("   \n ") == 0


@pytest.mark.parametrize("bad", [None, ["a", "b"], 5])
def test_non_str_raises(bad):
    with pytest.raises(TypeError):
        wordcount(bad)
