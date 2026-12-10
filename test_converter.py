import pytest
from decimal import Decimal, InvalidOperation

from converter import convert

def test_convert():
    assert convert(["10", "+", "4"]) == [Decimal('10'), '+', Decimal('4')]
    assert convert(["12.5", "*", "-3"]) == [Decimal('12.5'), '*', Decimal('-3')]
    assert convert(["20", "%"]) == [Decimal('20'), '%']

def test_convert_with_invalid_expression():
    with pytest.raises(ValueError):
        convert(["1.2.3"])
    with pytest.raises(ValueError):
        convert(["abc"])
    with pytest.raises(ValueError):
        convert(["."])