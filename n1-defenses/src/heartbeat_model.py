"""Monitor de disponibilidade com relogio experimental."""

import math


class HeartbeatMonitor:

    def __init__(self, timeout):

        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Invalid timeout")

        self.timeout = float(timeout)
        self.pending = {}
        self.completed = {}
        self.expired = {}

        self.last_time = 0.0

    def _validate_time(self, now):

        if not math.isfinite(now):
            raise ValueError("Invalid time")

        if now < self.last_time:
            raise ValueError("Non-monotonic clock")

        self.last_time = float(now)

    def register(self, identifier, now):

        if not isinstance(identifier, str) or not identifier:
            raise ValueError("Invalid identifier")

        if (
            identifier in self.pending
            or identifier in self.completed
            or identifier in self.expired
        ):
            raise ValueError("Duplicate heartbeat")

        self._validate_time(now)

        self.pending[identifier] = float(now)

    def check(self, now):

        self._validate_time(now)

        expired = []

        for identifier, sent_at in list(
            self.pending.items()
        ):

            if now - sent_at >= self.timeout:

                self.expired[identifier] = {
                    "sent_at": sent_at,
                    "detected_at": float(now),
                    "detection_delay": now - sent_at,
                }

                del self.pending[identifier]

                expired.append(identifier)

        return expired

    def acknowledge(self, identifier, now):

        self.check(now)

        if identifier not in self.pending:
            return False

        sent_at = self.pending.pop(identifier)

        self.completed[identifier] = {
            "sent_at": sent_at,
            "received_at": float(now),
            "round_trip_time": now - sent_at,
        }

        return True

    def statistics(self):

        return {
            "pending": len(self.pending),
            "completed": len(self.completed),
            "expired": len(self.expired),
            "registered": (
                len(self.pending)
                + len(self.completed)
                + len(self.expired)
            ),
        }
