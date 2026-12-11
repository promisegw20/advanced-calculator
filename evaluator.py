from decimal import Decimal, InvalidOperation, DivisionByZero

def main():
    print(evaluate([Decimal('5'), '*', Decimal('-3')]))

def evaluate(expression):
    duplicate_expression = expression.copy()
    operators = [
        ('/', '*'),
        ('+', '-')
    ]

    for tier in operators:

        while any(i in duplicate_expression for i in tier):

            for index, token in enumerate(duplicate_expression):
                if token in tier:
                    operator_index = index
                    break

            left = duplicate_expression[operator_index - 1]
            right = duplicate_expression[operator_index + 1]

            if token == "/":
                try:
                    result = left / right
                except DivisionByZero:
                    raise ValueError("Cannot divide by zero")
                except InvalidOperation:
                    raise ValueError("Result is undefined")

            elif token == "*":
                result = left * right
                
            elif token == "+":
                result = left + right

            elif token == "-":
                result = left - right

            duplicate_expression[operator_index - 1 : operator_index + 2] = [result]
                
    return duplicate_expression[0]


if __name__ == "__main__":
    main()