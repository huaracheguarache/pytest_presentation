import pytest
from arithmetic import divide, multiply


@pytest.mark.slow
@pytest.mark.parametrize(
    ['a', 'b', 'expected'], [(2, 5, 10), (0, 5, 0), (-1, 3, -3)]
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.xfail
@pytest.mark.parametrize(
    ['a', 'b', 'expected'], [(10, 2, 100), (0, 2, 100), (10, -1, 100)]
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)
