def _parse(version: str) -> list[int]:
    if not isinstance(version, str):
        raise ValueError(f"version must be a string, got {type(version).__name__}")
    components = []
    for part in version.split("."):
        if not part or not part.isascii() or not part.isdigit():
            raise ValueError(f"invalid version component: {part!r}")
        components.append(int(part))
    return components


def compare_versions(left: str, right: str) -> int:
    left_parts = _parse(left)
    right_parts = _parse(right)
    width = max(len(left_parts), len(right_parts))
    left_parts.extend([0] * (width - len(left_parts)))
    right_parts.extend([0] * (width - len(right_parts)))
    if left_parts < right_parts:
        return -1
    if left_parts > right_parts:
        return 1
    return 0
