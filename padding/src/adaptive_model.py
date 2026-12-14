"""Modelo didatico de preenchimento de intervalos sinteticos."""

import math

import numpy as np


MAX_EVENTS = 100_000


def adaptive_padding(original, threshold, max_per_gap=10):
    """Preenche intervalos longos em series artificiais."""

    original = np.asarray(original, dtype=float)

    if original.ndim != 1:
        raise ValueError("Expected one-dimensional series")

    if not np.all(np.isfinite(original)):
        raise ValueError("Non-finite events")

    if np.any(original < 0):
        raise ValueError("Negative timestamps")

    if np.any(np.diff(original) < 0):
        raise ValueError("Non-chronological events")

    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Invalid threshold")

    if (
        isinstance(max_per_gap, bool)
        or not isinstance(max_per_gap, int)
        or not 1 <= max_per_gap <= MAX_EVENTS
    ):
        raise ValueError("Invalid event limit")

    artificial = []

    for left, right in zip(original, original[1:]):

        gap = right - left

        if gap <= threshold:
            continue

        ratio = gap / threshold

        count = (
            max_per_gap
            if not math.isfinite(ratio)
            or ratio > max_per_gap
            else math.ceil(ratio) - 1
        )

        if len(artificial) + count > MAX_EVENTS:
            raise ValueError("Simulation exceeds event limit")

        positions = np.linspace(
            left,
            right,
            count + 2,
        )[1:-1]

        artificial.extend(
            float(t)
            for t in positions
            if left < t < right
        )

    return np.asarray(artificial, dtype=float)
