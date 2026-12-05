import pytest

from week03.linalg_tools import (
    dot,
    norm,
    cosine_similarity,
    matmul,
    numerical_gradient,
    gradient_descent,
)


def test_dot() -> None:
    """Check the dot product calculation.
    Verify that two vectors produce the expected result.
    """
    assert dot([1, 2, 3], [4, 5, 6]) == 32


def test_dot_wrong_shapes() -> None:
    """Check how dot handles vectors of different lengths.
    Verify that an invalid input raises ValueError.
    """
    with pytest.raises(ValueError):
        dot([1, 2], [3, 4, 5])


def test_norm() -> None:
    """Check the magnitude calculation of a vector.
    Verify that the vector [3, 4] has a magnitude of 5.
    """
    assert norm([3, 4]) == 5


def test_cosine_similarity() -> None:
    """Check cosine similarity between two vectors.
    Verify that the calculated value is approximately correct.
    """
    assert cosine_similarity([1, 0], [1, 1]) == pytest.approx(0.7071, abs=0.001)


def test_matmul() -> None:
    """Check multiplication of two matrices.
    Verify that the resulting matrix contains the expected values.
    """
    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]
    assert matmul(a, b) == [[19, 22], [43, 50]]


def test_matmul_wrong_shapes() -> None:
    """Check matrix multiplication with incompatible dimensions.
    Verify that invalid dimensions raise ValueError.
    """
    with pytest.raises(ValueError):
        matmul([[1, 2]], [[1, 2]])


def test_numerical_gradient() -> None:
    """Check numerical gradient for a quadratic function.
    Verify that the estimated derivatives are approximately correct.
    """
    f = lambda x: x[0] ** 2 + 3 * x[1] ** 2
    result = numerical_gradient(f, [2, 1])
    assert result == pytest.approx([4, 6], abs=0.001)


def test_numerical_gradient_cubic() -> None:
    """Check numerical gradient for a cubic function.
    Verify that the derivative at x=2 is approximately 12.
    """
    f = lambda x: x[0] ** 3
    result = numerical_gradient(f, [2])
    assert result[0] == pytest.approx(12, abs=0.001)


def test_gradient_descent_one_step() -> None:
    """Check gradient descent after one update.
    Verify that the position moves toward the function minimum.
    """
    f = lambda x: (x[0] - 3) ** 2
    grad = lambda x: numerical_gradient(f, x)
    path = gradient_descent(grad, [0.0], 0.1, 1)
    assert path[-1][0] == pytest.approx(0.6, abs=0.001)


def test_gradient_descent_fifty_steps() -> None:
    """Check gradient descent after fifty updates.
    Verify that the final position approaches the minimum at x=3.
    """
    f = lambda x: (x[0] - 3) ** 2
    grad = lambda x: numerical_gradient(f, x)
    path = gradient_descent(grad, [0.0], 0.1, 50)
    assert path[-1][0] == pytest.approx(2.99996, abs=0.001)
