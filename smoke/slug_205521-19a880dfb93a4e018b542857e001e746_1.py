import re


def slugify(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", text).lower().strip("-")
