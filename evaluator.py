from decimal import Decimal, InvalidOperation

def main():
    print(evaluate([Decimal('2'), '*', Decimal('3'), '+', Decimal('4'), '*', Decimal('5')]))

def evaluate(expression):
    operators = [
        ('/', '*'),
        ('+', '-')
    ]

    for tier in operators:

        while any(i in expression for i in tier):

            for index, token in enumerate(expression):
                if token in tier:
                    operator_index = index
                    break

            left = expression[operator_index - 1]
            right = expression[operator_index + 1]

            if token == "/":
                result = left / right

            elif token == "*":
                result = left * right
                
            elif token == "+":
                result = left + right

            elif token == "-":
                result = left - right

            expression[operator_index - 1 : operator_index + 2] = [result]
                
    return result


if __name__ == "__main__":
    main()