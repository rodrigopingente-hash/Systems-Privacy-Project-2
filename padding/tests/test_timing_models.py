import numpy as np
import pytest

from timing_models import (
    random_padding,
    constant_rate_padding,
)


def test_random_reproducibility():

    x = random_padding(10, 5, seed=42)
    y = random_padding(10, 5, seed=42)

    np.testing.assert_array_equal(x, y)


def test_random_order():

    x = random_padding(10, 5)

    assert np.all(np.diff(x) >= 0)


def test_random_window():

    x = random_padding(10, 5)

    assert np.all(x >= 0)
    assert np.all(x < 10)


def test_random_zero_rate():

    assert len(random_padding(10, 0)) == 0


def test_random_expected_count():

    counts = [
        len(random_padding(10, 5, seed=i))
        for i in range(500)
    ]

    assert np.mean(counts) == pytest.approx(
        50, rel=0.05
    )


@pytest.mark.parametrize(
    "duration,rate",
    [
        (0, 1),
        (-1, 1),
        (10, -1),
        (float("inf"), 1),
        (10, float("nan")),
        (1000, 1000),
    ],
)
def test_invalid_parameters(duration, rate):

    with pytest.raises(ValueError):
        random_padding(duration, rate)

    with pytest.raises(ValueError):
        constant_rate_padding([], duration, rate)


def test_constant_empty():

    result = constant_rate_padding([], 4, 1)

    np.testing.assert_allclose(
        result, [0.5, 1.5, 2.5, 3.5]
    )


def test_constant_occupied():

    result = constant_rate_padding(
        [0.2, 2.3], 4, 1
    )

    np.testing.assert_allclose(
        result, [1.5, 3.5]
    )


def test_constant_all_occupied():

    result = constant_rate_padding(
        [0.2, 1.2, 2.2, 3.2], 4, 1
    )

    assert len(result) == 0


def test_constant_multiple_events():

    result = constant_rate_padding(
        [0.1, 0.2, 0.3], 3, 1
    )

    np.testing.assert_allclose(
        result, [1.5, 2.5]
    )


def test_constant_partial_slot():

    result = constant_rate_padding([], 2.25, 1)

    np.testing.assert_allclose(
        result, [0.5, 1.5, 2.125]
    )


def test_constant_zero_rate():

    assert len(
        constant_rate_padding([0.2], 4, 0)
    ) == 0


def test_constant_preserves_original():

    original = np.array([0.2, 2.3])
    before = original.copy()

    constant_rate_padding(original, 4, 1)

    np.testing.assert_array_equal(
        original, before
    )


@pytest.mark.parametrize(
    "original",
    [
        [-0.1],
        [4],
        [float("nan")],
        [[0.1, 0.2]],
    ],
)
def test_invalid_original(original):

    with pytest.raises(ValueError):
        constant_rate_padding(original, 4, 1)
