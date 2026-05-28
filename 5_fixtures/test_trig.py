import math

import pytest
from trig import Circle


@pytest.fixture
def my_circle():
    return Circle(10)


def test_circumference(my_circle):
    assert my_circle.circumference() == 2 * math.pi * 10


def test_area(my_circle):
    assert my_circle.area() == math.pi * 10**2
