import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from anonymity_model import evaluate_anonymity


class AnonymityModelTests(unittest.TestCase):

    def test_baseline(self):
        result = evaluate_anonymity(5, 0)
        self.assertEqual(result["anonymity_set"], 5)
        self.assertAlmostEqual(
            result["identification_probability"], 0.2
        )

    def test_single_candidate(self):
        result = evaluate_anonymity(5, 4)
        self.assertEqual(result["anonymity_set"], 1)
        self.assertEqual(
            result["identification_probability"], 1
        )
        self.assertEqual(result["entropy_bits"], 0)

    def test_intermediate_case(self):
        result = evaluate_anonymity(5, 3)
        self.assertEqual(result["anonymity_set"], 2)
        self.assertEqual(result["entropy_bits"], 1)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            evaluate_anonymity(1, 0)

    def test_invalid_known_count(self):
        with self.assertRaises(ValueError):
            evaluate_anonymity(5, 5)

    def test_negative_known_count(self):
        with self.assertRaises(ValueError):
            evaluate_anonymity(5, -1)

    def test_monotonic_probability(self):
        probabilities = [
            evaluate_anonymity(10, k)
            ["identification_probability"]
            for k in range(10)
        ]
        self.assertEqual(
            probabilities, sorted(probabilities)
        )

    def test_monotonic_entropy(self):
        entropies = [
            evaluate_anonymity(10, k)["entropy_bits"]
            for k in range(10)
        ]
        self.assertEqual(
            entropies, sorted(entropies, reverse=True)
        )
