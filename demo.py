from calculator import Calculator


if __name__ == "__main__":
    print("10 + 5 =", Calculator.add(10, 5))
    print("10 - 5 =", Calculator.subtract(10, 5))
    print("10 * 5 =", Calculator.multiply(10, 5))
    print("20 / 4 =", Calculator.divide(20, 4))
    print("19 — простое число:", Calculator.is_prime_number(19))

    try:
        Calculator.divide(10, 0)
    except ZeroDivisionError as error:
        print("Корректная обработка:", error)
