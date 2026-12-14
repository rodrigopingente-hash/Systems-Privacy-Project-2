import numpy as np
import pytest

from adaptive_model import adaptive_padding


def test_empty_series():
    assert len(adaptive_padding([], 1)) == 0


def test_single_event():
    assert len(adaptive_padding([1], 1)) == 0


def test_short_gaps():
    assert len(
        adaptive_padding([0, 0.2, 0.5], 1)
    ) == 0


def test_equal_threshold():
    assert len(
        adaptive_padding([0, 1, 2], 1)
    ) == 0


def test_long_gap():

    result = adaptive_padding([0, 4], 1)

    np.testing.assert_allclose(
        result, [1, 2, 3]
    )


def test_partial_gap():

    result = adaptive_padding([0, 2.5], 1)

    np.testing.assert_allclose(
        result, [2.5 / 3, 5 / 3]
    )


def test_multiple_gaps():

    result = adaptive_padding(
        [0, 0.5, 3.5, 4], 1
    )

    np.testing.assert_allclose(
        result, [1.5, 2.5]
    )


def test_duplicate_events():

    result = adaptive_padding(
        [0, 0, 2, 2], 1
    )

    np.testing.assert_allclose(result, [1])


def test_limit_per_gap():

    result = adaptive_padding(
        [0, 100], 1, max_per_gap=3
    )

    np.testing.assert_allclose(
        result, [25, 50, 75]
    )


def test_preserves_original():

    original = np.array([0, 1, 5, 7])
    before = original.copy()

    adaptive_padding(original, 1)

    np.testing.assert_array_equal(
        original, before
    )


def test_reproducibility():

    original = [0, 2, 5, 10]

    np.testing.assert_array_equal(
        adaptive_padding(original, 1),
        adaptive_padding(original, 1),
    )


def test_event_order():

    result = adaptive_padding(
        [0, 3, 7, 10], 1
    )

    assert np.all(np.diff(result) > 0)


@pytest.mark.parametrize(
    "original",
    [
        [2, 1],
        [-1, 0],
        [0, float("nan")],
        [0, float("inf")],
        [[0, 1]],
    ],
)
def test_invalid_original(original):

    with pytest.raises(ValueError):
        adaptive_padding(original, 1)


@pytest.mark.parametrize(
    "threshold",
    [0, -1, float("inf"), float("nan")],
)
def test_invalid_threshold(threshold):

    with pytest.raises(ValueError):
        adaptive_padding([0, 2], threshold)


@pytest.mark.parametrize(
    "limit",
    [0, -1, 1.5, True, 100001],
)
def test_invalid_limit(limit):

    with pytest.raises(ValueError):
        adaptive_padding(
            [0, 2], 1, max_per_gap=limit
        )
