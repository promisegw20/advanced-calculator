import pytest
from decimal import Decimal, InvalidOperation, DivisionByZero

from calculator.evaluator import evaluate, perform_calculation, validate

@pytest.mark.parametrize("expression, expected", [
    # Basic arithmetic
    ([Decimal('6'), '/', Decimal('2')], Decimal('3')),
    ([Decimal('10'), '+', Decimal('4')], Decimal('14')),
    ([Decimal('10'), '-', Decimal('4')], Decimal('6')),

    # Operator precedence
    ([Decimal('10'), '+', Decimal('4'), '*', Decimal('2')], Decimal('18')),
    ([Decimal('2'), '*', Decimal('3'), '+', Decimal('4'), '*', Decimal('5')], Decimal('26')),

    # Left-to-right associativity
    ([Decimal('8'), '/', Decimal('2'), '*', Decimal('4')], Decimal('16')),
    ([Decimal('10'), '-', Decimal('4'), '-', Decimal('3')], Decimal('3')),

    # Decimal precision
    ([Decimal('0.1'), '+', Decimal('0.2')], Decimal('0.3')),

    # Negative numbers
    ([Decimal('-3'), '+', Decimal('8')], Decimal('5')),
    ([Decimal('5'), '*', Decimal('-3')], Decimal('-15')),

    # Complex expressions
    ([Decimal('3'), '+', Decimal('6'), '/', Decimal('2'), '-', Decimal('1')], Decimal('5')),
    ([Decimal('100'), '-', Decimal('20'), '/', Decimal('4'), '*', Decimal('2'), '+', Decimal('1')], Decimal('91')),
])
def test_evaluate(expression, expected):
    assert evaluate(expression) == expected


def test_evaluate_with_single_number():
    assert evaluate([Decimal('5')]) == Decimal('5')


def test_original_list_not_mutated():
    original = [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]

    result = evaluate(original)

    assert result == Decimal('20.5')
    assert original == [Decimal('12.5'), '+', Decimal('4'), '*', Decimal('2')]


@pytest.mark.parametrize("expression, error", [
    ([Decimal('5'), '/', Decimal('0')], "Cannot divide by zero"),
    ([Decimal('0'), '/', Decimal('0')], "Result is undefined"),
    ([Decimal('5'), '/', Decimal('0'), '*', Decimal('2')], "Cannot divide by zero"),
    ([], "Invalid expression"),
])
def test_evaluate_errors(expression, error):
    with pytest.raises(ValueError, match=error):
        evaluate(expression)


@pytest.mark.parametrize("expression, expected", [
    ([Decimal('0'), '/', Decimal('5')], Decimal('0')),
    ([Decimal('0'), '/', Decimal('12.5')], Decimal('0')),
])
def test_evaluate_zero_as_dividend(expression, expected):
    assert evaluate(expression) == expected


@pytest.mark.parametrize("expression, expected", [
    ([Decimal('200'), '+', Decimal('10'), '%'], Decimal('220')),
    ([Decimal('200'), '*', Decimal('10'), '%'], Decimal('20')),
    ([Decimal('200'), '/', Decimal('10'), '%'], Decimal('2000')),
    ([Decimal('200'), '-', Decimal('10'), '%'], Decimal('180')),
    ([Decimal('200'), '+', Decimal('50'), '+', Decimal('10'), '%'], Decimal('275')),
    ([Decimal('200'), '+', Decimal('50'), '*', Decimal('3'), '+', Decimal('10'), '%'], Decimal('385')),
    ([Decimal('20'), '%'], Decimal('0.2')),
])
def test_evaluate_percentages(expression, expected):
    assert evaluate(expression) == expected


# VALID EXPRESSIONS
@pytest.mark.parametrize("expression", [
    [Decimal('5'), '+', Decimal('3')],
    [Decimal('5'), '*', Decimal('-3')],
    [Decimal('20'), '%'],
])
def test_validate_valid_expressions(expression):
    assert validate(expression) is None


# INVALID EXPRESSIONS
@pytest.mark.parametrize("expression", [
    ['*', Decimal('5')],
    [Decimal('5'), '+', '*', Decimal('3')],
    [Decimal('20'), '%', '%'],
    ['%', Decimal('20')]
])
def test_validate_invalid_expressions(expression):
    with pytest.raises(ValueError, match="Invalid expression"):
        validate(expression)


# INCOMPLETE EXPRESSIONS
@pytest.mark.parametrize("expression", [
    [Decimal('5'), '+'],
    [Decimal('5'), '*'],
    [Decimal('5'), '+', Decimal('3'), '*'],
])
def test_validate_incomplete_expressions(expression):
    with pytest.raises(ValueError, match="Incomplete expression"):
        validate(expression)


@pytest.mark.parametrize("expression, expected", [
    ([Decimal('10'), '+', Decimal('5')], Decimal('15')),
    ([Decimal('10'), '+', Decimal('5'), '*', Decimal('2')], Decimal('20')),
    ([Decimal('20'), '/', Decimal('5'), '*', Decimal('2')], Decimal('8')),
])
def test_perform_calculation(expression, expected):
    assert perform_calculation(expression) == expected

@pytest.mark.parametrize("expression, expected", [
    ([Decimal('200'), '+', Decimal('10'), '%', '+', Decimal('5'), '%'], Decimal('231')),
    ([Decimal('200'), '*', Decimal('10'), '%', '+', Decimal('5'), '%'], Decimal('21')),
    ([Decimal('200'), '-', Decimal('50'), '+', Decimal('10'), '%'], Decimal('165')),
    ([Decimal('20'), '%', '-', Decimal('5')], Decimal('-4.8')),
])

def test_evaluate_percentages(expression, expected):
    assert evaluate(expression) == expected