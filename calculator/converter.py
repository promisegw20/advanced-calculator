from decimal import Decimal, InvalidOperation

def main():
     print(convert(["12.5", "*", "-3"]))

def convert(expression):
     result = []
     for token in expression:
          if token in ["+", "-", "*", "/", "%"]:
               result.append(token)
          else:
               try:
                   result.append(Decimal(token))
               except InvalidOperation:
                    raise ValueError(f"Invalid expression '{token}'")
     return result


if __name__ == "__main__":
     main()