import re

_NON_ALNUM = re.compile(r"[^A-Za-z0-9]+")


def slugify(text: str) -> str:
    # Filter before lowercasing so non-ASCII chars that lowercase to ASCII
    # (e.g. the Kelvin sign) are treated as separators, not letters.
    return _NON_ALNUM.sub("-", text).strip("-").lower()
