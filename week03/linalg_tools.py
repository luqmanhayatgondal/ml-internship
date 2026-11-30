
from collections.abc import Callable


def dot(a: list[float], b: list[float]) -> float:
    """Calculate the dot product of two vectors.
    This helps measure the mathematical relationship between vectors.
    """
    if len(a) != len(b):
        raise ValueError("Both vectors must have the same length.")

    result = 0.0

    for i in range(len(a)):
        result += a[i] * b[i]

    return result


def norm(a: list[float]) -> float:
    """Calculate the length or magnitude of a vector.
    This helps measure the size of a vector in linear algebra.
    """
    total = 0.0

    for value in a:
        total += value * value

    return total ** 0.5


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Calculate the cosine similarity between two vectors.
    This measures how similar their directions are.
    """
    magnitude_a = norm(a)
    magnitude_b = norm(b)

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cosine similarity is undefined for a zero vector.")

    return dot(a, b) / (magnitude_a * magnitude_b)


def matmul(
    A: list[list[float]],
    B: list[list[float]]
) -> list[list[float]]:
    """Multiply two matrices using nested loops.
    This performs matrix multiplication without using NumPy.
    """
    if not A or not B:
        raise ValueError("Matrices must not be empty.")

    if any(len(row) != len(A[0]) for row in A):
        raise ValueError("Matrix A must be rectangular.")

    if any(len(row) != len(B[0]) for row in B):
        raise ValueError("Matrix B must be rectangular.")

    if len(A[0]) != len(B):
        raise ValueError("Number of columns in A must equal rows in B.")

    result = []

    for i in range(len(A)):
        row = []

        for j in range(len(B[0])):
            total = 0.0

            for k in range(len(B)):
                total += A[i][k] * B[k][j]

            row.append(total)

        result.append(row)

    return result


def numerical_gradient(
    f: Callable[[list[float]], float],
    x: list[float],
    h: float = 1e-5
) -> list[float]:
    """Estimate a function's gradient using finite differences.
    This approximates partial derivatives numerically.
    """
    if h <= 0:
        raise ValueError("h must be greater than zero.")

    gradient = []

    for i in range(len(x)):
        x_forward = x.copy()
        x_backward = x.copy()

        x_forward[i] += h
        x_backward[i] -= h

        derivative = (f(x_forward) - f(x_backward)) / (2 * h)
        gradient.append(derivative)

    return gradient


def gradient_descent(
    grad: Callable[[list[float]], list[float]],
    x0: list[float],
    lr: float,
    steps: int
) -> list[list[float]]:
    """Move a starting position against the gradient repeatedly.
    This helps find a function's minimum value.
    """
    if steps < 0:
        raise ValueError("Steps must not be negative.")

    x = x0.copy()
    path = [x.copy()]

    for _ in range(steps):
        gradient = grad(x)

        if len(gradient) != len(x):
            raise ValueError("Gradient and position must have the same length.")

        for i in range(len(x)):
            x[i] -= lr * gradient[i]

        path.append(x.copy())

    return path
