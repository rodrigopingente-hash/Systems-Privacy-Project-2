"""Testes deterministicos do observador Heartbeat."""

import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from heartbeat_observer import HeartbeatObserver


class HeartbeatObserverTests(unittest.TestCase):

    def setUp(self):
        self.observer = HeartbeatObserver(2.0)

    def test_normal_delivery(self):

        self.observer.register("a", 0.0)

        self.assertEqual(
            self.observer.observe_delivery("a", 0.5),
            "normal",
        )

        self.assertEqual(self.observer.poll(3.0), [])
        self.assertEqual(self.observer.statistics()["alerts"], 0)

    def test_missing_delivery(self):

        self.observer.register("a", 0.0)

        self.assertEqual(self.observer.poll(1.9), [])

        alerts = self.observer.poll(2.0)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["detection_delay"], 2.0)

    def test_late_delivery(self):

        self.observer.register("a", 0.0)
        self.observer.poll(2.0)

        self.assertEqual(
            self.observer.observe_delivery("a", 3.0),
            "late",
        )

        stats = self.observer.statistics()

        self.assertEqual(stats["expired"], 1)
        self.assertEqual(stats["alerts"], 1)
        self.assertEqual(stats["late_deliveries"], 1)

    def test_no_duplicate_alerts(self):

        self.observer.register("a", 0.0)

        self.assertEqual(len(self.observer.poll(2.0)), 1)
        self.assertEqual(self.observer.poll(3.0), [])
        self.assertEqual(self.observer.poll(4.0), [])

    def test_duplicate_late_delivery(self):

        self.observer.register("a", 0.0)

        self.assertEqual(
            self.observer.observe_delivery("a", 3.0),
            "late",
        )

        self.assertEqual(
            self.observer.observe_delivery("a", 4.0),
            "duplicate",
        )

        self.assertEqual(
            self.observer.statistics()["late_deliveries"],
            1,
        )

    def test_duplicate_normal_delivery(self):

        self.observer.register("a", 0.0)

        self.assertEqual(
            self.observer.observe_delivery("a", 0.5),
            "normal",
        )

        self.assertEqual(
            self.observer.observe_delivery("a", 1.0),
            "duplicate",
        )

    def test_unknown_delivery(self):

        self.assertEqual(
            self.observer.observe_delivery("unknown", 0.5),
            "unknown",
        )

    def test_exact_deadline(self):

        self.observer.register("a", 0.0)

        self.assertEqual(
            self.observer.observe_delivery("a", 2.0),
            "late",
        )

    def test_multiple_pending_heartbeats(self):

        self.observer.register("a", 0.0)
        self.observer.register("b", 1.0)

        self.assertEqual(len(self.observer.poll(2.0)), 1)

        self.assertEqual(
            self.observer.observe_delivery("b", 2.5),
            "normal",
        )

        stats = self.observer.statistics()

        self.assertEqual(stats["registered"], 2)
        self.assertEqual(stats["expired"], 1)
        self.assertEqual(stats["completed"], 1)
        self.assertEqual(stats["pending"], 0)


if __name__ == "__main__":
    unittest.main()
