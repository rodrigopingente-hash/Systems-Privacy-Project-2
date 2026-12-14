"""Modelo analitico de anonimato para lotes sinteticos."""

import math


def evaluate_anonymity(threshold, known_messages):
    if not isinstance(threshold, int) or threshold < 2:
        raise ValueError("Invalid threshold")

    if not isinstance(known_messages, int):
        raise ValueError("Invalid known message count")

    if not 0 <= known_messages < threshold:
        raise ValueError("Invalid known message count")

    candidates = threshold - known_messages

    return {
        "threshold": threshold,
        "known_messages": known_messages,
        "anonymity_set": candidates,
        "identification_probability": 1 / candidates,
        "entropy_bits": math.log2(candidates),
        "anonymity_reduction": known_messages / threshold,
    }
