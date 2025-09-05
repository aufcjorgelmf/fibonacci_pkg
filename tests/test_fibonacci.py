import pytest
from fibonacci_pkg.fibonacci import fibonacci_iterativo, fibonacci_recursivo

def test_fibonacci_iterativo():
    assert fibonacci_iterativo(1) == [0]
    assert fibonacci_iterativo(5) == [0, 1, 1, 2, 3]

def test_fibonacci_recursivo():
    assert fibonacci_recursivo(1) == 0
    assert fibonacci_recursivo(2) == 1
    assert fibonacci_recursivo(6) == 5

