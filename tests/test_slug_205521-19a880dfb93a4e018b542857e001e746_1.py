import importlib.util
from pathlib import Path

_SRC = Path(__file__).resolve().parent.parent / "smoke" / "slug_205521-19a880dfb93a4e018b542857e001e746_1.py"
_spec = importlib.util.spec_from_file_location("slug_under_test", _SRC)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
slugify = _module.slugify


def test_hello_world():
    assert slugify("Hello World") == "hello-world"


def test_runs_of_separators_collapse():
    assert slugify("a  --  b!!c") == "a-b-c"


def test_no_leading_or_trailing_dash():
    assert slugify("  ..Hello World!!  ") == "hello-world"


def test_empty_and_punctuation_only():
    assert slugify("") == ""
    assert slugify("!!! ---") == ""


def test_non_ascii_letters_are_separators():
    assert slugify("café au lait") == "caf-au-lait"


def test_case_folding_non_ascii_are_separators():
    assert slugify("\u0130") == ""
    assert slugify("\u212a") == ""
