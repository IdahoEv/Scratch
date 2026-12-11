from smoke.slug import slugify


def test_joins_words_with_hyphen():
    assert slugify("Hello World") == "hello-world"


def test_collapses_runs_and_strips_edges():
    assert slugify("  --Foo__Bar!!  ") == "foo-bar"


def test_empty_input_returns_empty():
    assert slugify("") == ""


def test_all_punctuation_returns_empty():
    assert slugify("!?*&") == ""


def test_non_ascii_letters_are_separators():
    assert slugify("Café au lait") == "caf-au-lait"


def test_non_ascii_that_lowercases_to_ascii_is_a_separator():
    assert slugify("aKb") == "a-b"
