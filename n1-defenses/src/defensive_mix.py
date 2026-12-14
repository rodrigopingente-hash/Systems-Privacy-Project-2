"""Extensao experimental do mix para mensagens sinteticas."""

import argparse
import logging
import sys
import uuid

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(
    0, str(ROOT / "n1-attack/reference")
)

from mix_server import ThresholdMix, serve


class DefensiveMix(ThresholdMix):

    def __init__(
        self,
        threshold=5,
        dummy_count=0,
        verbose=False,
    ):

        if not isinstance(threshold, int) or threshold < 1:
            raise ValueError("Invalid threshold")

        if not isinstance(dummy_count, int):
            raise ValueError("Invalid dummy count")

        if not 0 <= dummy_count <= 100:
            raise ValueError("Invalid dummy count")

        super().__init__(
            threshold=threshold,
            verbose=verbose,
        )

        self.dummy_count = dummy_count

    def _flush_locked(self):

        for _ in range(self.dummy_count):

            self.pool.append({
                "type": "send",
                "id": uuid.uuid4().hex,
                "from": "synthetic-mix",
                "to": "synthetic-sink",
                "body": "synthetic-test-message",
                "artificial": True,
            })

        super()._flush_locked()


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--port", type=int, default=9000
    )

    parser.add_argument(
        "--threshold", type=int, default=5
    )

    parser.add_argument(
        "--dummy-count", type=int, default=0
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    mix = DefensiveMix(
        threshold=args.threshold,
        dummy_count=args.dummy_count,
    )

    serve("127.0.0.1", args.port, mix)


if __name__ == "__main__":
    main()
