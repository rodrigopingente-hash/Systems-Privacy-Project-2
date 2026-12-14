import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scripts")
)

from simulate_anonymity import wilson_interval


class SimulationTests(unittest.TestCase):

    def test_zero_successes(self):
        lower, upper = wilson_interval(0, 1000)

        self.assertAlmostEqual(lower, 0)
        self.assertGreater(upper, 0)

    def test_all_successes(self):
        lower, upper = wilson_interval(1000, 1000)

        self.assertLess(lower, 1)
        self.assertAlmostEqual(upper, 1)

    def test_half_successes(self):
        lower, upper = wilson_interval(500, 1000)

        self.assertLess(lower, 0.5)
        self.assertGreater(upper, 0.5)

    def test_interval_bounds(self):
        for successes in (0, 1, 200, 500, 999, 1000):

            lower, upper = wilson_interval(
                successes, 1000
            )

            self.assertTrue(
                0 <= lower <= upper <= 1
            )

    def test_larger_sample(self):
        small = wilson_interval(50, 100)
        large = wilson_interval(500, 1000)

        self.assertLess(
            large[1] - large[0],
            small[1] - small[0],
        )
