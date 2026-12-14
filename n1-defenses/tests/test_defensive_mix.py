import unittest

from defensive_mix import DefensiveMix


class DefensiveMixTests(unittest.TestCase):

    def create_batch(self, count):

        mix = DefensiveMix(
            threshold=5,
            dummy_count=count,
        )

        originals = [
            {
                "type": "send",
                "id": f"original-{i}",
                "from": "synthetic-sender",
                "to": "synthetic-recipient",
                "body": f"message-{i}",
            }
            for i in range(5)
        ]

        with mix.pool_lock:

            mix.pool.extend(originals)

            mix._flush_locked()

        return mix, originals

    def test_baseline(self):

        mix, _ = self.create_batch(0)

        self.assertEqual(
            len(mix.fired_batches[-1]), 5
        )

    def test_dummy_messages(self):

        mix, _ = self.create_batch(2)

        batch = mix.fired_batches[-1]

        self.assertEqual(len(batch), 7)

        self.assertEqual(
            sum(
                m.get("artificial", False)
                for m in batch
            ),
            2,
        )

    def test_original_preservation(self):

        mix, originals = self.create_batch(3)

        batch = mix.fired_batches[-1]

        for original in originals:

            self.assertIn(original, batch)

    def test_pool_reset(self):

        mix, _ = self.create_batch(2)

        self.assertEqual(mix.pool, [])

    def test_batch_index(self):

        mix, _ = self.create_batch(2)

        self.assertEqual(mix.batch_index, 1)

    def test_unique_identifiers(self):

        mix, _ = self.create_batch(5)

        batch = mix.fired_batches[-1]

        self.assertEqual(
            len({m["id"] for m in batch}),
            len(batch),
        )

    def test_invalid_dummy_count(self):

        for count in (-1, 101, 1.5):

            with self.subTest(count=count):

                with self.assertRaises(ValueError):

                    DefensiveMix(dummy_count=count)


if __name__ == "__main__":
    unittest.main()
