import pytest
from decimal import Decimal, InvalidOperation

from calculator.converter import convert

@pytest.mark.parametrize("expression, expected", [
    (["10", "+", "4"], [Decimal('10'), '+', Decimal('4')]),
    (["12.5", "*", "-3"], [Decimal('12.5'), '*', Decimal('-3')]),
    (["20", "%"], [Decimal('20'), '%'])
])
def test_convert(expression, expected):
    assert convert(expression) == expected


@pytest.mark.parametrize("expression", [
    ["1.2.3"],
    ["abc"],
    ["."]
])
def test_convert_with_invalid_expression(expression):
    with pytest.raises(ValueError):
        convert(expression)