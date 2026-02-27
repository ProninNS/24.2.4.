import pytest

from app.calc import Calculator

class TestCalc:
    def setup(self):
        self.calc = Calculator

    def test_adding_succes(self):
        assert self.calc.adding(self, 1, 1) == 2

    def test_subtracting_succes(self):
        assert self.calc.subtraction(self, 3, 2) == 1

    def test_multiplication_succes(self):
        assert self.calc.multiply(self, 2, 2) == 4

    def test_division_succes(self):
        assert self.calc.division(self, 8, 2) == 4

    def test_zero_division(self):
        with pytest.raises(ZeroDivisionError):
            self.calc.division(self, 1, 0)

    def teardown(self):
        print('Teardown')