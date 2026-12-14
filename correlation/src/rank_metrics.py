"""Metricas ordinais para series numericas sinteticas."""

import numpy as np
from scipy.stats import spearmanr


def spearman_correlation(x, y):
    """Calcula a associacao monotonica entre duas series."""

    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)

    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("Expected one-dimensional sequences")

    if len(x) != len(y):
        raise ValueError("Sequences must have equal length")

    if len(x) < 3:
        raise ValueError("At least three observations required")

    if not np.all(np.isfinite(x)):
        raise ValueError("Non-finite values in x")

    if not np.all(np.isfinite(y)):
        raise ValueError("Non-finite values in y")

    if np.all(x == x[0]) or np.all(y == y[0]):
        raise ValueError("Constant sequence")

    score = float(spearmanr(x, y).statistic)

    if not np.isfinite(score):
        raise ValueError("Undefined correlation")

    return score
