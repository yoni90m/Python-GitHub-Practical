"""Unit tests for addition.py using pytest."""

from addition import add


def test_add_positive_numbers():
    assert add(2, 3) == 5
    assert add(10, 25) == 35


def test_add_negative_numbers():
    assert add(-4, -6) == -10
    assert add(-5, 3) == -2


def test_add_zero():
    assert add(0, 7) == 7
    assert add(0, 0) == 0
