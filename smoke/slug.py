import re

_NON_ALNUM = re.compile(r"[^A-Za-z0-9]+")


def slugify(text: str) -> str:
    """Return a lowercase URL slug: ASCII letters and digits joined by single dashes."""
    return _NON_ALNUM.sub("-", text).strip("-").lower()
