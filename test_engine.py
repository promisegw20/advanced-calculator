import pytest

from engine import tokenize

def test_tokenize():
    assert tokenize("3 + 4") == ["3", "+", "4"]
    assert tokenize("10 - 2 * 5") == ["10", "-", "2", "*", "5"]
    assert tokenize("3.14 / 2") == ["3.14", "/", "2"]
    assert tokenize("   7   *   9   ") == ["7", "*", "9"]
    assert tokenize("12.5 + 3.75 - 1.25") == ["12.5", "+", "3.75", "-", "1.25"]
    assert tokenize("10+4*2") == ["10", "+", "4", "*", "2"]

def test_tokenize_with_negative_numbers():
    assert tokenize("-3 + 4") == ["-3", "+", "4"]
    assert tokenize("10 - -2 * 5") == ["10", "-", "-2", "*", "5"]
    assert tokenize("-3.14 / 2") == ["-3.14", "/", "2"]
    assert tokenize("   -7   *   9   ") == ["-7", "*", "9"]
    assert tokenize("12.5 + -3.75 - 1.25") == ["12.5", "+", "-3.75", "-", "1.25"]
    assert tokenize("3 + -4") == ["3", "+", "-4"]
    assert tokenize("7-2") == ["7", "-", "2"]
    assert tokenize("5*-3") == ["5", "*", "-3"]

def test_tokenize_with_invalid_expression():
    with pytest.raises(ValueError):
        tokenize("3 + 4a")
    with pytest.raises(ValueError):
        tokenize("10 - 2 * 5$")
    with pytest.raises(ValueError):
        tokenize("3.14 / 2#")
    with pytest.raises(ValueError):
        tokenize("   7   *   9   @")

def test_tokenize_with_empty_string():
    assert tokenize("") == []

def test_tokenize_with_only_whitespace():
    assert tokenize("   ") == []

def test_tokenize_with_multiple_spaces():
    assert tokenize("3   +   4") == ["3", "+", "4"]
    assert tokenize("10 -   2 * 5") == ["10", "-", "2", "*", "5"]
    assert tokenize("3.14 /   2") == ["3.14", "/", "2"]
    assert tokenize("12.5 +   3.75 - 1.25") == ["12.5", "+", "3.75", "-", "1.25"]

def test_tokenize_with_percent_operator():
    assert tokenize("3 % 4") == ["3", "%", "4"]
    assert tokenize("10 - 2 % 5") == ["10", "-", "2", "%", "5"]
    assert tokenize("3.14 / 2 % 1") == ["3.14", "/", "2", "%", "1"]
    assert tokenize("   7   *   9   %   2   ") == ["7", "*", "9", "%", "2"]
    assert tokenize("12.5 + 3.75 - 1.25 % 0.5") == ["12.5", "+", "3.75", "-", "1.25", "%", "0.5"]
    assert tokenize("20%-5") == ["20", "%", "-", "5"]