import numpy as np

from week04.regression_scratch import (
    fit_scaler,
    transform,
    predict,
    cost,
    gradients,
    gradient_descent,
)


def test_cost_is_zero_for_perfect_predictions():
    """Check that a perfect model produces zero cost.
    This verifies that the cost function measures prediction errors correctly.
    """
    X = np.array([[1.0], [2.0], [3.0]])
    y = np.array([3.0, 5.0, 7.0])

    w = np.array([2.0])
    b = 1.0

    result = cost(X, y, w, b)

    assert result == 0.0


def test_prediction_and_gradient_shapes():
    """Check that predictions and gradients have the correct shapes.
    This ensures that model calculations return the expected dimensions.
    """
    X = np.array(
        [
            [1.0, 2.0],
            [3.0, 4.0],
            [5.0, 6.0],
        ]
    )

    y = np.array([5.0, 11.0, 17.0])
    w = np.array([2.0, 1.0])
    b = 0.0

    predictions = predict(X, w, b)
    dw, db = gradients(X, y, w, b)

    assert predictions.shape == (3,)
    assert dw.shape == (2,)
    assert isinstance(db, float)


def test_gradients_match_numerical_gradients():
    """Compare analytical gradients with numerical approximations.
    This checks whether the gradient calculations are mathematically correct.
    """
    X = np.array(
        [
            [1.0, 2.0],
            [2.0, 1.0],
            [3.0, 4.0],
            [4.0, 3.0],
        ]
    )

    y = np.array([5.0, 6.0, 11.0, 12.0])

    w = np.array([0.5, -0.3])
    b = 0.2

    dw, db = gradients(X, y, w, b)

    epsilon = 1e-5

    numerical_dw = np.zeros_like(w)

    for i in range(len(w)):
        w_plus = w.copy()
        w_minus = w.copy()

        w_plus[i] += epsilon
        w_minus[i] -= epsilon

        cost_plus = cost(X, y, w_plus, b)
        cost_minus = cost(X, y, w_minus, b)

        numerical_dw[i] = (cost_plus - cost_minus) / (2 * epsilon)

    numerical_db = (cost(X, y, w, b + epsilon) - cost(X, y, w, b - epsilon)) / (
        2 * epsilon
    )

    assert np.allclose(dw, numerical_dw, atol=1e-5)
    assert np.isclose(db, numerical_db, atol=1e-5)


def test_cost_decreases_during_training():
    """Check that a suitable learning rate reduces the cost.
    This verifies that gradient descent learns from the training data.
    """
    X = np.array(
        [
            [1.0],
            [2.0],
            [3.0],
            [4.0],
        ]
    )

    y = np.array([3.0, 5.0, 7.0, 9.0])

    _, _, costs = gradient_descent(
        X,
        y,
        lr=0.1,
        epochs=100,
    )

    assert len(costs) == 100
    assert np.all(np.diff(costs) < 0)


def test_gradient_descent_matches_least_squares():
    """Compare gradient descent parameters with the least-squares solution.
    Both methods should produce nearly identical parameters after convergence.
    """
    X = np.array(
        [
            [1.0, 2.0],
            [2.0, 1.0],
            [3.0, 4.0],
            [4.0, 3.0],
            [5.0, 6.0],
            [6.0, 5.0],
        ]
    )

    y = np.array([8.0, 7.0, 18.0, 17.0, 28.0, 27.0])

    w, b, _ = gradient_descent(
        X,
        y,
        lr=0.01,
        epochs=10000,
    )

    X_with_bias = np.c_[
        np.ones(X.shape[0]),
        X,
    ]

    least_squares_params = np.linalg.lstsq(
        X_with_bias,
        y,
        rcond=None,
    )[0]

    expected_b = least_squares_params[0]
    expected_w = least_squares_params[1:]

    assert np.allclose(w, expected_w, atol=1e-3)
    assert np.isclose(b, expected_b, atol=1e-3)


def test_scaler_produces_zero_mean_and_unit_std():
    """Check that scaling produces zero mean and unit standard deviation.
    This verifies that the scaler standardises each training feature correctly.
    """
    X = np.array(
        [
            [10.0, 100.0],
            [20.0, 200.0],
            [30.0, 300.0],
            [40.0, 400.0],
        ]
    )

    mean, std = fit_scaler(X)

    X_scaled = transform(X, mean, std)

    assert np.allclose(X_scaled.mean(axis=0), 0.0)
    assert np.allclose(X_scaled.std(axis=0), 1.0)
