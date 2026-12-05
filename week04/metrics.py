import numpy as np


def mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Calculate the mean absolute error between actual and predicted values.

    It returns the average absolute difference between both arrays.
    """
    if len(y_true) != len(y_pred):
        raise ValueError("Both arrays must have the same length")

    return float(np.mean(np.abs(y_true - y_pred)))


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Calculate the root mean squared error between actual and predicted values.

    Squaring gives larger errors more influence, and the square root returns the result to the original unit.
    """
    if len(y_true) != len(y_pred):
        raise ValueError("Both arrays must have the same length")

    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))


def r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Calculate the R-squared score for actual and predicted values.

    It compares prediction errors with the total variation in actual values.
    """
    if len(y_true) != len(y_pred):
        raise ValueError("Both arrays must have the same length")

    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)

    if ss_tot == 0:
        raise ValueError("R-squared is undefined when actual values are constant")

    return float(1 - (ss_res / ss_tot))
