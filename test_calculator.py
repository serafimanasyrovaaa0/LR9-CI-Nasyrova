import pytest
from calculator import Calculator


@pytest.mark.parametrize("a,b,expected", [
    (4, 6, 10), (-5, 2, -3), (0, 0, 0), (0.1, 0.2, 0.3)
])
def test_add(a, b, expected):
    assert Calculator.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (9, 4, 5), (-3, -7, 4), (2.5, 0.5, 2)
])
def test_subtract(a, b, expected):
    assert Calculator.subtract(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (5, 7, 35), (-4, 3, -12), (0, 15, 0)
])
def test_multiply(a, b, expected):
    assert Calculator.multiply(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (24, 6, 4), (-9, 3, -3), (1, 4, 0.25)
])
def test_divide(a, b, expected):
    assert Calculator.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [0, 5, -8])
def test_division_by_zero(a):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        Calculator.divide(a, 0)


@pytest.mark.parametrize("n,expected", [
    (-7, False), (0, False), (1, False), (2, True), (3, True),
    (4, False), (19, True), (25, False), (97, True), (100, False)
])
def test_prime(n, expected):
    assert Calculator.is_prime_number(n) is expected


@pytest.mark.parametrize("value", [1.5, "17", True, None])
def test_prime_wrong_type(value):
    with pytest.raises(TypeError, match="Ожидается целое число"):
        Calculator.is_prime_number(value)
