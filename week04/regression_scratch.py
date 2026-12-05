import numpy as np


def fit_scaler(X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Calculate the mean and standard deviation of each feature.
    These values will be reused to scale training and test data consistently.
    """
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0)

    std = np.where(std == 0, 1, std)

    return mean, std


def transform(X: np.ndarray, mean: np.ndarray, std: np.ndarray) -> np.ndarray:
    """Standardise features using previously calculated training statistics.
    Reusing the same mean and standard deviation keeps training and test data consistent.
    """
    return (X - mean) / std


def predict(X: np.ndarray, w: np.ndarray, b: float) -> np.ndarray:
    """Calculate predictions using the feature values, weights, and bias.
    The result contains one predicted target value for each row in X.
    """
    return X @ w + b


def cost(X: np.ndarray, y: np.ndarray, w: np.ndarray, b: float) -> float:
    """Calculate half the mean squared error of the model predictions.
    A lower cost means the predictions are closer to the actual target values.
    """
    predictions = predict(X, w, b)
    errors = predictions - y
    return float(np.mean(errors**2) / 2)


def gradients(
    X: np.ndarray, y: np.ndarray, w: np.ndarray, b: float
) -> tuple[np.ndarray, float]:
    """Calculate the gradients of the cost with respect to weights and bias.
    These gradients show how the parameters should change to reduce the cost.
    """
    predictions = predict(X, w, b)
    errors = predictions - y

    n = len(y)

    dw = (X.T @ errors) / n
    db = np.mean(errors)

    return dw, float(db)


def gradient_descent(
    X: np.ndarray, y: np.ndarray, lr: float, epochs: int
) -> tuple[np.ndarray, float, list[float]]:
    """Train a linear regression model by repeatedly updating its parameters.
    Return the final weights, bias, and cost recorded after every training epoch.
    """
    w = np.zeros(X.shape[1])
    b = 0.0

    costs = []

    for _ in range(epochs):
        dw, db = gradients(X, y, w, b)

        w = w - lr * dw
        b = b - lr * db

        current_cost = cost(X, y, w, b)
        costs.append(current_cost)

        if not np.isfinite(current_cost):
            break

    return w, b, costs
