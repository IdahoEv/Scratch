from smoke.slug import slugify


def test_slugify_hello_world():
    assert slugify("Hello World") == "hello-world"


def test_slugify_lowercases():
    assert slugify("Already LOWERCASE Text") == "already-lowercase-text"


def test_slugify_collapses_separator_runs():
    assert slugify("a  --  b!!c") == "a-b-c"


def test_slugify_keeps_digits():
    assert slugify("Version 2 Beta 10") == "version-2-beta-10"


def test_slugify_treats_underscore_and_whitespace_as_separators():
    assert slugify("foo_bar\tbaz") == "foo-bar-baz"


def test_slugify_treats_non_ascii_letters_as_separators():
    assert slugify("café au lait") == "caf-au-lait"


def test_slugify_strips_leading_and_trailing_separators():
    assert slugify("  --Hello, World!--  ") == "hello-world"


def test_slugify_empty_input():
    assert slugify("") == ""


def test_slugify_all_punctuation():
    assert slugify("!@#$%^&*()") == ""
