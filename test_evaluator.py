import pytest
from decimal import Decimal, InvalidOperation

from evaluator import evaluate

def test_evaluate():
    assert evaluate([Decimal('6'), '/', Decimal('2')]) == Decimal('3')
    assert evaluate([Decimal('10'), '+',  Decimal('4')]) == Decimal('14')
    assert evaluate([Decimal('10'), '+',  Decimal('4'), '*', Decimal('2')]) == Decimal('18')
    assert evaluate([Decimal('8'), '/', Decimal('2'), '*', Decimal('4')]) == Decimal('16')
    assert evaluate([Decimal('8'), '*', Decimal('2'), '/', Decimal('4')]) == Decimal('4')
    assert evaluate([Decimal('10'), '-', Decimal('4'), '-', Decimal('3')]) == Decimal('3')
    assert evaluate([Decimal('0.1'), '+', Decimal('0.2')])

def test_evaluate_with_single_number():
    assert evaluate([Decimal('5')]) == Decimal('5')

def test_original_list_not_mutated():
    original = [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]

    result = evaluate(original)

    assert result == Decimal('20.5')
    assert original == [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]