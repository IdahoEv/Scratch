import re

_NON_ALNUM_RUN = re.compile(r"[^A-Za-z0-9]+")


def slugify(text: str) -> str:
    """Turn arbitrary text into an uppercase URL slug."""
    return _NON_ALNUM_RUN.sub("-", text).strip("-").upper()
