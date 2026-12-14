"""Observacao de entregas e alertas de disponibilidade."""

from heartbeat_model import HeartbeatMonitor


class HeartbeatObserver:

    def __init__(self, timeout):
        self.monitor = HeartbeatMonitor(timeout)
        self.alerts = {}
        self.late_deliveries = {}

    def register(self, identifier, now):
        self.monitor.register(identifier, now)

    def poll(self, now):

        self.monitor.check(now)

        new_alerts = []

        for identifier, expiration in self.monitor.expired.items():

            if identifier not in self.alerts:

                alert = {
                    "identifier": identifier,
                    "event": "heartbeat_timeout",
                    "detected_at": expiration["detected_at"],
                    "detection_delay": expiration["detection_delay"],
                    "response": "availability_alert",
                }

                self.alerts[identifier] = alert
                new_alerts.append(alert)

        return new_alerts

    def observe_delivery(self, identifier, now):

        self.poll(now)

        if identifier in self.monitor.expired:

            if identifier in self.late_deliveries:
                return "duplicate"

            expiration = self.monitor.expired[identifier]

            self.late_deliveries[identifier] = {
                "received_at": now,
                "elapsed_seconds": (
                    now - expiration["sent_at"]
                ),
                "lateness_seconds": (
                    now
                    - expiration["sent_at"]
                    - self.monitor.timeout
                ),
            }

            return "late"

        if identifier in self.monitor.completed:
            return "duplicate"

        if self.monitor.acknowledge(identifier, now):
            return "normal"

        return "unknown"

    def statistics(self):

        return {
            **self.monitor.statistics(),
            "alerts": len(self.alerts),
            "late_deliveries": len(self.late_deliveries),
        }
