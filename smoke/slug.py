import re

_NON_ALNUM = re.compile(r"[^A-Za-z0-9]+")


def slugify(text: str) -> str:
    # Substitute before lowercasing: some non-ASCII characters (e.g. the
    # Kelvin sign) lowercase to ASCII letters and must stay separators.
    return _NON_ALNUM.sub("-", text).strip("-").lower()
