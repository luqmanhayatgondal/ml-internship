
import pytest

from week03.linalg_tools import (
    dot,
    norm,
    cosine_similarity,
    matmul,
    numerical_gradient,
    gradient_descent,
)


def test_dot():
    assert dot([1, 2, 3], [4, 5, 6]) == 32


def test_dot_wrong_shapes():
    with pytest.raises(ValueError):
        dot([1, 2], [3, 4, 5])


def test_norm():
    assert norm([3, 4]) == 5


def test_cosine_similarity():
    assert cosine_similarity([1, 0], [1, 1]) == pytest.approx(0.7071, abs=0.001)


def test_matmul():
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    assert matmul(A, B) == [[19, 22], [43, 50]]


def test_matmul_wrong_shapes():
    with pytest.raises(ValueError):
        matmul([[1, 2]], [[1, 2]])


def test_numerical_gradient():
    f = lambda x: x[0]**2 + 3*x[1]**2
    result = numerical_gradient(f, [2, 1])
    assert result == pytest.approx([4, 6], abs=0.001)


def test_numerical_gradient_cubic():
    f = lambda x: x[0]**3
    result = numerical_gradient(f, [2])
    assert result[0] == pytest.approx(12, abs=0.001)


def test_gradient_descent_one_step():
    f = lambda x: (x[0] - 3)**2
    grad = lambda x: numerical_gradient(f, x)
    path = gradient_descent(grad, [0.0], 0.1, 1)
    assert path[-1][0] == pytest.approx(0.6, abs=0.001)


def test_gradient_descent_fifty_steps():
    f = lambda x: (x[0] - 3)**2
    grad = lambda x: numerical_gradient(f, x)
    path = gradient_descent(grad, [0.0], 0.1, 50)
    assert path[-1][0] == pytest.approx(2.99996, abs=0.001)
