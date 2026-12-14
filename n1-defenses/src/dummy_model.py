"""Modelo defensivo de mensagens artificiais sinteticas."""

import random

from dataclasses import dataclass


@dataclass(frozen=True)
class SyntheticMessage:
    identifier: str
    payload: bytes
    artificial: bool = False


def extend_batch(messages, dummy_count, seed=42):

    messages = tuple(messages)

    if not messages:
        raise ValueError("Empty batch")

    if (
        isinstance(dummy_count, bool)
        or not isinstance(dummy_count, int)
        or not 0 <= dummy_count <= 10000
    ):
        raise ValueError("Invalid dummy count")

    if any(message.artificial for message in messages):
        raise ValueError("Expected original messages")

    identifiers = {
        message.identifier
        for message in messages
    }

    if len(identifiers) != len(messages):
        raise ValueError("Duplicate identifiers")

    rng = random.Random(seed)

    result = list(messages)

    for index in range(dummy_count):

        identifier = f"synthetic-dummy-{index}"

        while identifier in identifiers:
            identifier += "-extra"

        identifiers.add(identifier)

        result.append(
            SyntheticMessage(
                identifier=identifier,
                payload=rng.randbytes(128),
                artificial=True,
            )
        )

    rng.shuffle(result)

    return tuple(result)


def batch_statistics(messages):

    original = sum(
        not message.artificial
        for message in messages
    )

    artificial = sum(
        message.artificial
        for message in messages
    )

    if original == 0:
        raise ValueError("No original messages")

    return {
        "original": original,
        "artificial": artificial,
        "total": original + artificial,
        "overhead_percent": (
            100 * artificial / original
        ),
    }
