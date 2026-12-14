import sys
import unittest
from pathlib import Path
from unittest.mock import patch

REFERENCE = Path(__file__).resolve().parents[1] / "reference"
sys.path.insert(0, str(REFERENCE))

import mix_server
import proxy
import receiver


class ThresholdMixTests(unittest.TestCase):

    def setUp(self):
        self.mix = mix_server.ThresholdMix(threshold=5)

    def message(self, index):
        return {
            "type": "send",
            "from": f"synthetic-{index}",
            "to": "test-recipient",
            "body": f"test-message-{index}",
        }

    def test_initial_state(self):
        self.assertEqual(len(self.mix.pool), 0)
        self.assertEqual(self.mix.batch_index, 0)

    def test_threshold_not_reached(self):
        for index in range(4):
            self.mix.submit(self.message(index))

        self.assertEqual(len(self.mix.pool), 4)
        self.assertEqual(self.mix.batch_index, 0)

    def test_complete_batch(self):
        for index in range(5):
            self.mix.submit(self.message(index))

        self.assertEqual(self.mix.batch_index, 1)
        self.assertEqual(len(self.mix.pool), 0)
        self.assertEqual(len(self.mix.fired_batches[0]), 5)

    def test_message_preservation(self):
        for index in range(5):
            self.mix.submit(self.message(index))

        expected = {
            f"test-message-{index}" for index in range(5)
        }

        actual = {
            message["body"]
            for message in self.mix.fired_batches[0]
        }

        self.assertEqual(actual, expected)

    def test_shuffle_invoked(self):
        with patch.object(mix_server.random, "shuffle") as shuffle:
            for index in range(5):
                self.mix.submit(self.message(index))

            shuffle.assert_called_once()

    def test_multiple_batches(self):
        for index in range(10):
            self.mix.submit(self.message(index))

        self.assertEqual(self.mix.batch_index, 2)
        self.assertEqual(len(self.mix.fired_batches), 2)
        self.assertEqual(len(self.mix.pool), 0)

    def test_remaining_messages(self):
        for index in range(7):
            self.mix.submit(self.message(index))

        self.assertEqual(self.mix.batch_index, 1)
        self.assertEqual(len(self.mix.pool), 2)

    def test_reference_imports(self):
        self.assertTrue(callable(proxy.main))
        self.assertTrue(callable(receiver.main))


if __name__ == "__main__":
    unittest.main()
