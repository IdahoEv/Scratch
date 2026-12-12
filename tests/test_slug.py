from smoke.slug import slugify


def test_slugify_hello_world():
    assert slugify("Hello World") == "HELLO-WORLD"


def test_slugify_uppercases():
    assert slugify("Already lowercase Text") == "ALREADY-LOWERCASE-TEXT"


def test_slugify_collapses_separator_runs():
    assert slugify("a  --  b!!c") == "A-B-C"


def test_slugify_keeps_digits():
    assert slugify("Version 2 Beta 10") == "VERSION-2-BETA-10"


def test_slugify_treats_underscore_and_whitespace_as_separators():
    assert slugify("foo_bar\tbaz") == "FOO-BAR-BAZ"


def test_slugify_treats_non_ascii_letters_as_separators():
    assert slugify("café au lait") == "CAF-AU-LAIT"


def test_slugify_strips_leading_and_trailing_separators():
    assert slugify("  --Hello, World!--  ") == "HELLO-WORLD"


def test_slugify_empty_input():
    assert slugify("") == ""


def test_slugify_all_punctuation():
    assert slugify("!@#$%^&*()") == ""
