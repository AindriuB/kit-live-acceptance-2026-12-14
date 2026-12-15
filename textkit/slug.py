"""URL-safe slug helper."""

import re

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text):
    if not isinstance(text, str):
        raise TypeError(f"slugify expects str, got {type(text).__name__}")
    return _NON_ALNUM.sub("-", text.lower()).strip("-")
