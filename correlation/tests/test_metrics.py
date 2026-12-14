import numpy as np
import pytest

from metrics import pearson_correlation, cross_correlation


def test_pearson_positive():
    assert pearson_correlation(
        [1, 2, 3, 4], [2, 4, 6, 8]
    ) == pytest.approx(1)


def test_pearson_negative():
    assert pearson_correlation(
        [1, 2, 3, 4], [8, 6, 4, 2]
    ) == pytest.approx(-1)


def test_pearson_zero():
    assert pearson_correlation(
        [1, 2, 3, 4], [1, 2, 2, 1]
    ) == pytest.approx(0, abs=1e-12)


def test_pearson_unequal_lengths():
    with pytest.raises(ValueError):
        pearson_correlation([1, 2, 3], [1, 2, 3, 4])


def test_pearson_constant():
    with pytest.raises(ValueError):
        pearson_correlation([1, 1, 1], [1, 2, 3])


@pytest.mark.parametrize("values", [
    [],
    [1],
    [1, 2],
    [1, 2, np.nan],
    [1, 2, np.inf],
    [[1, 2, 3]]
])
def test_invalid_sequence(values):
    with pytest.raises(ValueError):
        pearson_correlation(values, [1, 2, 3])


def test_cross_correlation_known_shift():
    result = cross_correlation(
        [2, 5, 1, 4, 3],
        [6, 1, 2, 5, 1, 4, 3, 7, 2]
    )

    assert result.score == pytest.approx(1)
    assert result.lag == 2
    assert result.overlap == 5
    assert result.evaluated_windows == 5
    assert result.valid_windows == 5


def test_cross_correlation_swapped_inputs():
    result = cross_correlation(
        [6, 1, 2, 5, 1, 4, 3, 7, 2],
        [2, 5, 1, 4, 3]
    )

    assert result.score == pytest.approx(1)
    assert result.lag == 2
    assert result.shorter_sequence == "y"


def test_cross_correlation_equal_lengths():
    result = cross_correlation(
        [1, 2, 4], [1, 2, 4]
    )

    assert result.score == pytest.approx(1)
    assert result.lag == 0
    assert result.evaluated_windows == 1


def test_cross_correlation_negative():
    result = cross_correlation(
        [1, 2, 3], [3, 2, 1]
    )

    assert result.score == pytest.approx(-1)


def test_cross_correlation_constant_window():
    result = cross_correlation(
        [1, 3, 2], [4, 4, 4, 1, 3, 2]
    )

    assert result.score == pytest.approx(1)
    assert result.lag == 3
    assert result.valid_windows == 3


def test_cross_correlation_all_windows_constant():
    with pytest.raises(ValueError):
        cross_correlation(
            [1, 2, 3], [4, 4, 4, 4]
        )


def test_cross_correlation_constant_shorter():
    with pytest.raises(ValueError):
        cross_correlation(
            [1, 1, 1], [1, 2, 3, 4]
        )


def test_cross_correlation_limited_lag():
    result = cross_correlation(
        [2, 5, 1, 4, 3],
        [6, 1, 2, 5, 1, 4, 3, 7, 2],
        max_lag=1
    )

    assert result.lag <= 1
    assert result.score < 1
    assert result.evaluated_windows == 2


def test_cross_correlation_invalid_lag():
    with pytest.raises(ValueError):
        cross_correlation(
            [1, 2, 3], [1, 2, 3, 4],
            max_lag=-1
        )
