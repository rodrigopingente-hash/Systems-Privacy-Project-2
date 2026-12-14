import unittest

from dummy_model import (
    SyntheticMessage,
    extend_batch,
    batch_statistics,
)


class DummyModelTests(unittest.TestCase):

    def setUp(self):

        self.original = tuple(
            SyntheticMessage(
                identifier=f"message-{i}",
                payload=b"R" * 128,
            )
            for i in range(5)
        )

    def test_batch_size(self):

        result = extend_batch(self.original, 2)

        self.assertEqual(len(result), 7)

    def test_original_preserved(self):

        result = extend_batch(self.original, 3)

        recovered = {
            message
            for message in result
            if not message.artificial
        }

        self.assertEqual(
            recovered,
            set(self.original),
        )

    def test_dummy_count(self):

        result = extend_batch(self.original, 3)

        self.assertEqual(
            sum(m.artificial for m in result),
            3,
        )

    def test_zero_padding(self):

        result = extend_batch(self.original, 0)

        self.assertEqual(
            set(result),
            set(self.original),
        )

    def test_overhead(self):

        result = extend_batch(self.original, 2)

        stats = batch_statistics(result)

        self.assertEqual(
            stats["overhead_percent"],
            40,
        )

    def test_reproducibility(self):

        self.assertEqual(
            extend_batch(self.original, 3, 42),
            extend_batch(self.original, 3, 42),
        )

    def test_unique_identifiers(self):

        result = extend_batch(self.original, 10)

        self.assertEqual(
            len({m.identifier for m in result}),
            len(result),
        )

    def test_empty_batch(self):

        with self.assertRaises(ValueError):
            extend_batch([], 2)

    def test_invalid_count(self):

        for count in (-1, 1.5, True, 10001):

            with self.subTest(count=count):

                with self.assertRaises(ValueError):
                    extend_batch(self.original, count)

    def test_duplicate_original(self):

        with self.assertRaises(ValueError):

            extend_batch(
                [self.original[0], self.original[0]],
                2,
            )


if __name__ == "__main__":
    unittest.main()
