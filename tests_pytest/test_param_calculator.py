import math, pytest
from src.calculator import add, divide, mean, power
@pytest.mark.parametrize("a,b,expected", [(1,2,3),(-5,5,0),(2.5,0.5,3.0)])
def test_add_param(a,b,expected): assert add(a,b)==expected
@pytest.mark.parametrize("a,b,expected", [(10,2,5),(-6,2,-3),(9.0,0.5,18.0)])
def test_divide_param(a,b,expected): assert divide(a,b)==expected
def test_divide_zero(): import pytest; 
# noqa: E701
with pytest.raises(ZeroDivisionError): divide(1,0)
@pytest.mark.parametrize("values,expected", [([2,4,6],4),([42],42),([],None)])
def test_mean_param(values,expected): assert mean(values)==expected
@pytest.mark.parametrize("a,b,expected", [(2,3,8),(5,0,1),(9,0.5,3)])
def test_power_param(a,b,expected): assert math.isclose(power(a,b),expected)