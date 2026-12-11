import re

_NON_ALNUM_RUN = re.compile(r"[^A-Za-z0-9]+")


def slugify(text: str) -> str:
    # Filter before lowercasing: some non-ASCII letters (e.g. the Kelvin sign) lowercase to ASCII.
    return _NON_ALNUM_RUN.sub("-", text).strip("-").lower()
