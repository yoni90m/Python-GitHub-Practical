"""Unit tests for subtraction.py using pytest."""

from subtraction import subtract


def test_subtract_positive_numbers():
    assert subtract(10, 4) == 6
    assert subtract(5, 9) == -4


def test_subtract_negative_numbers():
    assert subtract(-5, -3) == -2
    assert subtract(-5, 3) == -8


def test_subtract_zero():
    assert subtract(7, 0) == 7
    assert subtract(0, 0) == 0
