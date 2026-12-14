import unittest

from heartbeat_model import HeartbeatMonitor


class HeartbeatModelTests(unittest.TestCase):

    def test_registration(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        self.assertEqual(
            monitor.statistics()["pending"],
            1,
        )

    def test_acknowledgement(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        self.assertTrue(
            monitor.acknowledge("h1", 2)
        )

        self.assertEqual(
            monitor.completed["h1"]["round_trip_time"],
            2,
        )

    def test_no_premature_expiration(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        self.assertEqual(
            monitor.check(4.9),
            [],
        )

    def test_expiration(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        self.assertEqual(
            monitor.check(5),
            ["h1"],
        )

    def test_detection_delay(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 2)

        monitor.check(8)

        self.assertEqual(
            monitor.expired["h1"]["detection_delay"],
            6,
        )

    def test_late_acknowledgement(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        self.assertFalse(
            monitor.acknowledge("h1", 6)
        )

    def test_unknown_acknowledgement(self):

        monitor = HeartbeatMonitor(5)

        self.assertFalse(
            monitor.acknowledge("unknown", 1)
        )

    def test_duplicate_registration(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        with self.assertRaises(ValueError):
            monitor.register("h1", 1)

    def test_multiple_heartbeats(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)
        monitor.register("h2", 2)

        monitor.acknowledge("h2", 3)
        monitor.check(5)

        self.assertEqual(
            monitor.statistics(),
            {
                "pending": 0,
                "completed": 1,
                "expired": 1,
                "registered": 2,
            },
        )

    def test_no_duplicate_expiration(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 0)

        monitor.check(5)

        self.assertEqual(
            monitor.check(6),
            [],
        )

    def test_non_monotonic_clock(self):

        monitor = HeartbeatMonitor(5)

        monitor.register("h1", 2)

        with self.assertRaises(ValueError):
            monitor.check(1)

    def test_invalid_timeout(self):

        for timeout in (
            0, -1, float("inf"), float("nan")
        ):

            with self.subTest(timeout=timeout):

                with self.assertRaises(ValueError):
                    HeartbeatMonitor(timeout)


if __name__ == "__main__":
    unittest.main()
