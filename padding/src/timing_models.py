"""Modelos de eventos artificiais para simulacoes sinteticas."""

import math

import numpy as np


MAX_EVENTS = 100_000


def validate_window(duration, rate):

    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid duration")

    if not math.isfinite(rate) or rate < 0:
        raise ValueError("Invalid rate")

    if duration * rate > MAX_EVENTS:
        raise ValueError("Simulation exceeds event limit")


def random_padding(duration, rate, seed=42):
    """Simula um processo de Poisson numa janela finita."""

    validate_window(duration, rate)

    if rate == 0:
        return np.array([], dtype=float)

    rng = np.random.default_rng(seed)

    count = int(rng.poisson(duration * rate))

    if count > MAX_EVENTS:
        raise ValueError("Simulation exceeds event limit")

    return np.sort(
        rng.uniform(0, duration, count)
    )


def constant_rate_padding(original, duration, rate):
    """Preenche intervalos vazios numa serie sintetica."""

    validate_window(duration, rate)

    original = np.asarray(original, dtype=float)

    if original.ndim != 1:
        raise ValueError("Expected one-dimensional series")

    if not np.all(np.isfinite(original)):
        raise ValueError("Non-finite events")

    if np.any(original < 0) or np.any(original >= duration):
        raise ValueError("Event outside observation window")

    if rate == 0:
        return np.array([], dtype=float)

    count = math.ceil(duration * rate)

    occupied = {
        min(int(t * rate), count - 1)
        for t in original
    }

    artificial = []

    for index in range(count):

        if index in occupied:
            continue

        start = index / rate
        end = min((index + 1) / rate, duration)

        artificial.append((start + end) / 2)

    return np.asarray(artificial, dtype=float)
