import pytest

from decimal import Decimal
from calculator.display import format_result


@pytest.mark.parametrize("value, expected", [
    # Plain numbers stay plain
    (Decimal("100"), "100"),
    (Decimal("-4.8"), "-4.8"),
    (Decimal("2.5"), "2.5"),
    (Decimal("123456789.5"), "123456789.5"),

    # Trailing zeros and E notation are tidied away
    (Decimal("20.0"), "20"),
    (Decimal("0.50"), "0.5"),
    (Decimal("2.00E+3"), "2000"),
    (Decimal("1E+10"), "10000000000"),

    # Long answers are cut at 8 places
    (Decimal(1) / Decimal(3), "0.33333333"),
    (Decimal(2) / Decimal(3), "0.66666667"),
    (Decimal("0.125"), "0.125"),

    # School rounding: an exact 5 rounds up (away from zero)
    (Decimal("0.123456785"), "0.12345679"),
    (Decimal("-0.123456785"), "-0.12345679"),

    # Zero never shows a minus sign
    (Decimal("0"), "0"),
    (Decimal("-0"), "0"),
    (Decimal("-0.000000004"), "0"),
])
def test_format_result(value, expected):
    assert format_result(value) == expected
