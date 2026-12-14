"""Counting helpers."""


def wordcount(text):
    """Return the number of whitespace-separated words in ``text``."""
    if not isinstance(text, str):
        raise TypeError(f"wordcount expects str, got {type(text).__name__}")
    return len(text.split())
