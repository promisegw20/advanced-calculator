import pytest
from decimal import Decimal, InvalidOperation, DivisionByZero

from evaluator import evaluate

def test_evaluate():
    assert evaluate([Decimal('6'), '/', Decimal('2')]) == Decimal('3')
    assert evaluate([Decimal('10'), '+',  Decimal('4')]) == Decimal('14')
    assert evaluate([Decimal('10'), '+',  Decimal('4'), '*', Decimal('2')]) == Decimal('18')
    assert evaluate([Decimal('8'), '/', Decimal('2'), '*', Decimal('4')]) == Decimal('16')
    assert evaluate([Decimal('8'), '*', Decimal('2'), '/', Decimal('4')]) == Decimal('4')
    assert evaluate([Decimal('10'), '-', Decimal('4'), '-', Decimal('3')]) == Decimal('3')
    assert evaluate([Decimal('0.1'), '+', Decimal('0.2')]) == Decimal('0.3')
    assert evaluate([Decimal('3'), '+', Decimal('6'), '/', Decimal('2'), '-', Decimal('1')]) == Decimal('5')
    assert evaluate([Decimal('2'), '*', Decimal('3'), '+', Decimal('4'), '*', Decimal('5')]) == Decimal('26')
    assert evaluate([Decimal('100'), '-', Decimal('20'), '/', Decimal('4'), '*', Decimal('2'), '+', Decimal('1')]) == Decimal('91')
    assert evaluate([Decimal('-3'), '+', Decimal('8')]) == Decimal('5')
    assert evaluate([Decimal('5'), '*', Decimal('-3')]) == Decimal('-15')

def test_evaluate_with_single_number():
    assert evaluate([Decimal('5')]) == Decimal('5')

def test_original_list_not_mutated():
    original = [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]

    result = evaluate(original)

    assert result == Decimal('20.5')
    assert original == [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]

def test_evaluate_division_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        evaluate([Decimal('5'), '/', Decimal('0')])
    with pytest.raises(ValueError, match="Result is undefined"):
        evaluate([Decimal('0'), '/', Decimal('0')])
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        evaluate([Decimal('5'), '/', Decimal('0'), '*', Decimal('2')])
    with pytest.raises(ValueError, match="Invalid expression"):
        evaluate([])

def test_evaluate_zero_as_divider():
    assert evaluate([Decimal('0'), '/', Decimal('5')]) == Decimal('0')
    assert evaluate([Decimal('0'), '/', Decimal('12.5')]) == Decimal('0')

def test_evaluate_with_percentage_operator():
    assert evaluate([Decimal('200'), '+', Decimal('10'), '%']) == Decimal('220')
    assert evaluate([Decimal('200'), '*', Decimal('10'), '%']) == Decimal('20')
    assert evaluate([Decimal('200'), '/', Decimal('10'), '%']) == Decimal('2000')
    assert evaluate([Decimal('200'), '-', Decimal('10'), '%']) == Decimal('180')
    assert evaluate([Decimal('200'), '+', Decimal('50'), '+', Decimal('10'), '%']) == Decimal('275')
    assert evaluate([Decimal('200'), '+', Decimal('50'), '*', Decimal('3'), '+', Decimal('10'), '%']) == Decimal('385')
    assert evaluate([Decimal('20'), '%']) == Decimal('0.2')