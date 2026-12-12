from decimal import Decimal, InvalidOperation, DivisionByZero


def main():
    print(evaluate([Decimal('200'), '+', Decimal('10'), '%']))



def validate(expression):
    if not expression:
        raise ValueError("Invalid expression")

    expected_value = True

    for index, char in enumerate(expression):
        if isinstance(char, Decimal):
            if expected_value:
                expected_value = False
            else:
                raise ValueError("Invalid expression")
        elif char in ['/', '*', '+', '-']:
            if not expected_value:
                expected_value = True
            else:
                raise ValueError("Invalid expression")
        elif char == "%":
            if not expected_value:
                if expression[index - 1] == "%":
                    raise ValueError("Invalid expression") 
                    
                else:
                    expected_value = False
            else:
                raise ValueError("Invalid expression")
        else:
            raise ValueError("Invalid expression")

    if expected_value:
        raise ValueError("Incomplete expression")

    

def evaluate(expression):
    if not expression:
        raise ValueError("Invalid expression")
    
    duplicate_expression = expression.copy()

    while "%" in duplicate_expression:
        percentage_index = duplicate_expression.index("%")
        determining_operator = duplicate_expression[percentage_index - 2]
        determining_operand = duplicate_expression[percentage_index - 1]

        if percentage_index == 1 or determining_operator in ['/', '*']:
            duplicate_expression[percentage_index - 1 : percentage_index + 1] = [Decimal(determining_operand / 100)]
        else:
            percentage_base = perform_calculation(duplicate_expression[:percentage_index - 2])
            attempt_result = percentage_base * (determining_operand / 100)
            
            if determining_operator == "+":
                result = percentage_base + attempt_result

            elif determining_operator == "-":
                result = percentage_base - attempt_result


            duplicate_expression[:percentage_index + 1] = [result]


    return perform_calculation(duplicate_expression)



def perform_calculation(expression):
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