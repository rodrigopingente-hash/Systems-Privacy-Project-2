"""Servico autonomo de monitorizacao de disponibilidade local."""

import math
import time

from periodic_heartbeat import PeriodicHeartbeat


class HeartbeatService:

    def __init__(
        self,
        interval,
        timeout,
        poll_interval=0.05,
        clock=time.monotonic,
        sleep=time.sleep,
    ):
        if (
            not math.isfinite(poll_interval)
            or poll_interval <= 0
        ):
            raise ValueError("Invalid poll interval")

        self.clock = clock
        self.sleep = sleep
        self.poll_interval = float(poll_interval)

        self.scheduler = PeriodicHeartbeat(
            interval,
            timeout,
            start=clock(),
        )

        self.emissions = []
        self.deliveries = []
        self.running = False
        self.used = False

    def stop(self):
        self.running = False

    def run(self, duration, transport):

        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("Invalid duration")

        if self.used:
            raise RuntimeError("Service already used")

        self.used = True
        self.running = True

        started = self.clock()
        deadline = started + duration

        try:
            while self.running:

                now = self.clock()

                if now >= deadline:
                    break

                result = self.scheduler.tick(now)
                emission = result["emission"]

                if emission is not None:

                    self.emissions.append(
                        dict(emission)
                    )

                    transport.submit(
                        emission["identifier"],
                        now,
                    )

                for identifier in transport.poll(
                    self.clock()
                ):
                    observed_at = self.clock()

                    status = (
                        self.scheduler.observe_delivery(
                            identifier,
                            observed_at,
                        )
                    )

                    self.deliveries.append({
                        "identifier": identifier,
                        "observed_at": observed_at,
                        "status": status,
                    })

                remaining = deadline - self.clock()

                if remaining > 0 and self.running:
                    self.sleep(
                        min(
                            self.poll_interval,
                            remaining,
                        )
                    )

        finally:
            self.running = False

        return {
            "duration_seconds": (
                self.clock() - started
            ),
            "emissions": self.emissions,
            "deliveries": self.deliveries,
            "alerts": list(
                self.scheduler.observer.alerts.values()
            ),
            "statistics": (
                self.scheduler.statistics()
            ),
            "running": self.running,
        }
