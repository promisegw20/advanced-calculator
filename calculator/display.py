from decimal import Decimal, ROUND_HALF_UP

def main():
    print(format_result(Decimal('1') / Decimal('3')))
    print(format_result(Decimal('20.0')))
    print(format_result(Decimal('2.00E+3')))
    print(format_result(Decimal('-0')))
    print(format_result(Decimal('-0.000000004')))
    print(format_result(Decimal('0')))

def format_result(value):
    rounded_number = value.quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP)

    without_negative_zero = rounded_number + 0

    clean_display = format(without_negative_zero.normalize(), "f")

    return clean_display
 


if __name__ == "__main__":
    main()