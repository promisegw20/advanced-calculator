import pytest
from decimal  import Decimal

from calculator.calculate import calculate

@pytest.mark.parametrize("text, expected", [
    # Basic arithmetic and order of operations
    ("5", Decimal("5")),
    ("2+3*4", Decimal("14")),
    ("10 + 4 * 2", Decimal("18")),
    ("8 / 2 * 4", Decimal("16")),
    ("10 - 4 - 3", Decimal("3")),
    ("12.5 / 2 * 3", Decimal("18.75")),
    ("0.1 + 0.2", Decimal("0.3")),

    # Negative numbers
    ("-3 + 8", Decimal("5")),
    ("5 * -3", Decimal("-15")),
    ("5 - -3", Decimal("8")),
    ("7-2", Decimal("5")),

    # Percentages
    ("20%", Decimal("0.2")),
    ("200 + 10%", Decimal("220")),
    ("200 - 10%", Decimal("180")),
    ("200 * 10%", Decimal("20")),
    ("200 / 10%", Decimal("2000")),
    ("200 + 50 * 3 + 10%", Decimal("385")),
    ("200 + 10% + 5%", Decimal("231")),
    ("20% - 5", Decimal("-4.8")),
])
def test_calculate(text, expected):
    assert calculate(text) == expected


@pytest.mark.parametrize("text, error", [
    # Division
    ("5 / 0", "Cannot divide by zero"),
    ("5 / 0 * 2", "Cannot divide by zero"),
    ("200 / 0%", "Cannot divide by zero"),
    ("0 / 0", "Result is undefined"),

    # Incomplete
    ("5 +", "Incomplete expression"),
    ("5 -", "Incomplete expression"),

    # Invalid
    ("", "Invalid expression"),
    ("   ", "Invalid expression"),
    ("* 3", "Invalid expression"),
    ("5 * * 3", "Invalid expression"),
    ("5 + %", "Invalid expression"),
    ("20%%", "Invalid expression"),
    ("% 20", "Invalid expression"),
    ("5 $ 3", "Invalid expression"),
    ("1.2.3", "Invalid expression"),
])
def test_calculate_errors(text, error):
    with pytest.raises(ValueError, match=error):
        calculate(text)