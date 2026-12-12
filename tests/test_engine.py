import pytest

from calculator.engine import tokenize

@pytest.mark.parametrize("expression, expected", [
    ("3 + 4", ["3", "+", "4"]),
    ("10 - 2 * 5", ["10", "-", "2", "*", "5"]),
    ("3.14 / 2", ["3.14", "/", "2"]),
    ("   7   *   9   ", ["7", "*", "9"]),
    ("12.5 + 3.75 - 1.25", ["12.5", "+", "3.75", "-", "1.25"]),
    ("10+4*2", ["10", "+", "4", "*", "2"])
])
def test_tokenize(expression, expected):
    assert tokenize(expression) == expected


@pytest.mark.parametrize("expression, expected", [
    ("-3 + 4", ["-3", "+", "4"]),
    ("10 - -2 * 5", ["10", "-", "-2", "*", "5"]),
    ("-3.14 / 2", ["-3.14", "/", "2"]),
    ("   -7   *   9   ", ["-7", "*", "9"]),
    ("12.5 + -3.75 - 1.25", ["12.5", "+", "-3.75", "-", "1.25"]),
    ("3 + -4", ["3", "+", "-4"]),
    ("7-2", ["7", "-", "2"]),
    ("5*-3", ["5", "*", "-3"])
])
def test_tokenize_with_negative_numbers(expression, expected):
    assert tokenize(expression) == expected


@pytest.mark.parametrize("expression", [
    "3 + 4a",
    "10 - 2 * 5$",
    "3.14 / 2#",
    "   7   *   9   @"
])
def test_tokenize_with_invalid_expression(expression):
    with pytest.raises(ValueError):
        tokenize(expression)


def test_tokenize_with_empty_string():
    assert tokenize("") == []


def test_tokenize_with_only_whitespace():
    assert tokenize("   ") == []


@pytest.mark.parametrize("expression, expected", [
    ("3   +   4", ["3", "+", "4"]),
    ("10 -   2 * 5", ["10", "-", "2", "*", "5"]),
    ("3.14 /   2", ["3.14", "/", "2"]),
    ("12.5 +   3.75 - 1.25", ["12.5", "+", "3.75", "-", "1.25"])
])
def test_tokenize_with_multiple_spaces(expression, expected):
    assert tokenize(expression) == expected


@pytest.mark.parametrize("expression, expected", [
    ("3 % 4", ["3", "%", "4"]),
    ("10 - 2 % 5", ["10", "-", "2", "%", "5"]),
    ("3.14 / 2 % 1", ["3.14", "/", "2", "%", "1"]),
    ("   7   *   9   %   2   ", ["7", "*", "9", "%", "2"]),
    ("12.5 + 3.75 - 1.25 % 0.5", ["12.5", "+", "3.75", "-", "1.25", "%", "0.5"]),
    ("20%-5", ["20", "%", "-", "5"])
])
def test_tokenize_with_percent_operator(expression, expected):
    assert tokenize(expression) == expected