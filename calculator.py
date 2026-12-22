from math import isqrt


class Calculator:
    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Деление на ноль запрещено")
        return a / b

    @staticmethod
    def is_prime_number(n: int) -> bool:
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("Ожидается целое число")
        if n < 2:
            return False
        for divisor in range(2, isqrt(n) + 1):
            if n % divisor == 0:
                return False
        return True
