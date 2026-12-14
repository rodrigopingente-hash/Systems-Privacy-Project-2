import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from rank_metrics import spearman_correlation


def test_identical():
    x = [1, 2, 3, 4, 5]
    assert spearman_correlation(x, x) == pytest.approx(1)


def test_reversed():
    assert spearman_correlation(
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
    ) == pytest.approx(-1)


def test_monotonic_nonlinear():
    assert spearman_correlation(
        [1, 2, 3, 4, 5],
        [1, 4, 9, 16, 25],
    ) == pytest.approx(1)


def test_tied_values():
    assert spearman_correlation(
        [0, 0, 1, 2, 2],
        [0, 0, 3, 5, 5],
    ) == pytest.approx(1)


def test_zero_correlation():
    assert spearman_correlation(
        [1, 2, 3, 4],
        [2, 4, 1, 3],
    ) == pytest.approx(0)


def test_symmetry():
    x = [1, 3, 2, 5, 4]
    y = [2, 1, 5, 4, 3]

    assert spearman_correlation(x, y) == pytest.approx(
        spearman_correlation(y, x)
    )


@pytest.mark.parametrize(
    "x,y",
    [
        ([1, 2, 3], [1, 2, 3, 4]),
        ([1, 2], [1, 2]),
        ([1, 1, 1], [1, 2, 3]),
        ([1, 2, 3], [0, 0, 0]),
        ([1, np.nan, 3], [1, 2, 3]),
        ([1, 2, 3], [1, np.inf, 3]),
        ([[1, 2, 3]], [[1, 2, 3]]),
        ([], []),
    ],
)
def test_invalid_sequences(x, y):
    with pytest.raises(ValueError):
        spearman_correlation(x, y)
