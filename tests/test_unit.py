import pytest

class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

@pytest.fixture
def calculator():
    return Calculator()

@pytest.mark.unit
def test_add(calculator):
    assert calculator.add(2, 3) == 5
    assert calculator.add(-1, 1) == 0
    assert calculator.add(0, 0) == 0

@pytest.mark.unit
def test_subtract(calculator):
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(0, 5) == -5
    assert calculator.subtract(-3, -2) == -1

@pytest.mark.unit
def test_multiply(calculator):
    assert calculator.multiply(4, 5) == 20
    assert calculator.multiply(-2, 3) == -6
    assert calculator.multiply(0, 100) == 0

@pytest.mark.unit
def test_divide(calculator):
    assert calculator.divide(10, 2) == 5
    assert calculator.divide(-8, 4) == -2
    assert calculator.divide(5, 2) == 2.5

@pytest.mark.unit
def test_divide_by_zero(calculator):
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculator.divide(10, 0)

@pytest.mark.unit
@pytest.mark.parametrize("a, b, expected", [
    (1, 1, 2),
    (10, 5, 15),
    (-5, 3, -2),
    (0, 0, 0)
])
def test_add_parametrized(calculator, a, b, expected):
    assert calculator.add(a, b) == expected