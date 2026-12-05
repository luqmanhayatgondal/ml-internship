import numpy as np
import pytest

from week04.metrics import mae, rmse, r2


def test_mae_calculates_correctly():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([2, 2, 5])

    result = mae(y_true, y_pred)

    assert result == pytest.approx(1.0)


def test_rmse_calculates_correctly():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([2, 2, 5])

    result = rmse(y_true, y_pred)

    assert result == pytest.approx(1.291, abs=0.001)


def test_r2_perfect_predictions():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([1, 2, 3])

    result = r2(y_true, y_pred)

    assert result == pytest.approx(1.0)


def test_r2_zero_for_mean_predictions():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([2, 2, 2])

    result = r2(y_true, y_pred)

    assert result == pytest.approx(0.0)


def test_mae_raises_error_for_different_lengths():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([1, 2])

    with pytest.raises(ValueError):
        mae(y_true, y_pred)


def test_rmse_raises_error_for_different_lengths():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([1, 2])

    with pytest.raises(ValueError):
        rmse(y_true, y_pred)


def test_r2_raises_error_for_different_lengths():
    y_true = np.array([1, 2, 3])
    y_pred = np.array([1, 2])

    with pytest.raises(ValueError):
        r2(y_true, y_pred)


def test_mae_zero_for_identical_inputs():
    y_true = np.array([10, 20, 30])
    y_pred = np.array([10, 20, 30])

    result = mae(y_true, y_pred)

    assert result == pytest.approx(0.0)


def test_rmse_zero_for_identical_inputs():
    y_true = np.array([10, 20, 30])
    y_pred = np.array([10, 20, 30])

    result = rmse(y_true, y_pred)

    assert result == pytest.approx(0.0)
