import importlib.util
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parent.parent / "smoke" / "render_164100-941c6435969b4be9ac8a39712f5f200d_3.py"
_spec = importlib.util.spec_from_file_location("render_under_test", _SRC)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
render = _module.render


def test_replaces_placeholder():
    assert render("Hello {name}", {"name": "Ada"}) == "Hello Ada"


def test_missing_key_raises_key_error_naming_it():
    with pytest.raises(KeyError, match="name"):
        render("Hello {name}", {})


def test_doubled_braces_render_as_single_braces():
    assert render("{{name}} is {name}", {"name": "Ada"}) == "{name} is Ada"


def test_substituted_values_are_not_rescanned():
    assert render("{a}", {"a": "{b}}}"}) == "{b}}}"
