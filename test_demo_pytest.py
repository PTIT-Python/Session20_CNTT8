import pytest

from demo_pytest import add

def test_add_two_positive_number():
    assert add(3, 7) == 10

def test_add_two_negative_number():
    assert add(-3, -7) == -10

def test_exception_with_zero_number():
    with pytest.raises(ValueError):
        assert add(8, 0)
