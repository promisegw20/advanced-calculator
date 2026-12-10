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