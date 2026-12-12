from decimal import Decimal, InvalidOperation, DivisionByZero

def main():
    print(evaluate([Decimal('200'), '+', Decimal('10'), '%']))

def evaluate(expression):
    if not expression:
        raise ValueError("Invalid expression")
    
    duplicate_expression = expression.copy()
    for index, percentage in enumerate(duplicate_expression):
        if percentage == "%":
            percentage_index = index
            determining_operator = duplicate_expression[percentage_index - 2]
            determining_operand = duplicate_expression[percentage_index - 1]

            if percentage_index == 1 or determining_operator in ['/', '*']:
                duplicate_expression[percentage_index - 1 : percentage_index + 1] = [Decimal(determining_operand / 100)]
            else:
                percentage_base = calculate(duplicate_expression[:percentage_index - 2])
                
                attempt_result = percentage_base * (determining_operand / 100)
                
                if determining_operator == "+":
                    result = percentage_base + attempt_result

                elif determining_operator == "-":
                    result = percentage_base - attempt_result


                duplicate_expression[:percentage_index + 1] = [result]


    return calculate(duplicate_expression)

def validate(expression):
    ...

def calculate(expression):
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