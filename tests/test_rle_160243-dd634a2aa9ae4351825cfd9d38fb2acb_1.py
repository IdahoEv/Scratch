import importlib.util
from pathlib import Path

_MODULE_PATH = (
    Path(__file__).resolve().parent.parent
    / "smoke"
    / "rle_160243-dd634a2aa9ae4351825cfd9d38fb2acb_1.py"
)
_SPEC = importlib.util.spec_from_file_location("rle_160243", _MODULE_PATH)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
encode = _MODULE.encode


def test_encode_aaabbc():
    assert encode("aaabbc") == [("a", 3), ("b", 2), ("c", 1)]
