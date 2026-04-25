# filepath: python-agent-demo/test_calculator.py
import pytest
from main import add, subtract, multiply, divide


class TestCalculator:
    def test_add(self):
        assert add(10, 20) == 30
        assert add(-5, 5) == 0
        assert add(0, 0) == 0

    def test_subtract(self):
        assert subtract(50, 30) == 20
        assert subtract(10, 20) == -10
        assert subtract(0, 0) == 0

    def test_multiply(self):
        assert multiply(5, 7) == 35
        assert multiply(-3, 4) == -12
        assert multiply(0, 10) == 0

    def test_divide(self):
        assert divide(100, 4) == 25
        assert divide(10, 2) == 5
        assert divide(-10, 2) == -5

    def test_divide_by_zero(self):
        result = divide(10, 0)
        assert result == "Error: Division by zero"