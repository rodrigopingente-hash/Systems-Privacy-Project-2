"""Metricas de correlacao para sequencias IPAT."""

from dataclasses import dataclass

import numpy as np
from scipy.stats import pearsonr


@dataclass(frozen=True)
class CrossCorrelationResult:
    score: float
    lag: int
    overlap: int
    shorter_sequence: str
    evaluated_windows: int
    valid_windows: int


def validate_sequence(sequence):
    values = np.asarray(sequence, dtype=np.float64)

    if values.ndim != 1:
        raise ValueError("Expected one-dimensional sequence")

    if values.size < 3:
        raise ValueError("At least three values are required")

    if not np.all(np.isfinite(values)):
        raise ValueError("Non-finite values")

    return values


def pearson_correlation(x, y):
    """Calcula Pearson para sequencias de igual comprimento."""

    x = validate_sequence(x)
    y = validate_sequence(y)

    if x.size != y.size:
        raise ValueError("Sequences must have equal length")

    if np.all(x == x[0]) or np.all(y == y[0]):
        raise ValueError("Correlation undefined for constant sequence")

    result = float(pearsonr(x, y).statistic)

    if not np.isfinite(result):
        raise ValueError("Undefined correlation")

    return result


def cross_correlation(x, y, max_lag=None):
    """Procura o maior Pearson em janelas completas."""

    x = validate_sequence(x)
    y = validate_sequence(y)

    shorter_sequence = "x"

    if x.size > y.size:
        x, y = y, x
        shorter_sequence = "y"

    if np.all(x == x[0]):
        raise ValueError("Shorter sequence is constant")

    limit = y.size - x.size

    if max_lag is not None:
        if not isinstance(max_lag, int) or max_lag < 0:
            raise ValueError("max_lag must be a non-negative integer")

        limit = min(limit, max_lag)

    best_score = -np.inf
    best_lag = None
    valid_windows = 0

    for lag in range(limit + 1):
        window = y[lag:lag + x.size]

        if np.all(window == window[0]):
            continue

        score = pearson_correlation(x, window)
        valid_windows += 1

        if score > best_score:
            best_score = score
            best_lag = lag

    if best_lag is None:
        raise ValueError("No valid correlation windows")

    return CrossCorrelationResult(
        score=float(best_score),
        lag=best_lag,
        overlap=int(x.size),
        shorter_sequence=shorter_sequence,
        evaluated_windows=int(limit + 1),
        valid_windows=valid_windows
    )
