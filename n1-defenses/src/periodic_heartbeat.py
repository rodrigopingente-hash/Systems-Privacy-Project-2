"""Agendamento periodico de verificacoes de disponibilidade."""

import math

from heartbeat_observer import HeartbeatObserver


class PeriodicHeartbeat:

    def __init__(self, interval, timeout, start=0.0):

        if not math.isfinite(interval) or interval <= 0:
            raise ValueError("Invalid interval")

        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Invalid timeout")

        if not math.isfinite(start):
            raise ValueError("Invalid start time")

        self.interval = float(interval)
        self.start = float(start)
        self.observer = HeartbeatObserver(timeout)

        self.sequence = 0
        self.last_now = float(start)

    @property
    def next_due(self):

        return self.start + self.sequence * self.interval

    def advance(self, now):

        if not math.isfinite(now):
            raise ValueError("Invalid time")

        if now < self.last_now:
            raise ValueError("Clock moved backwards")

        self.last_now = now

    def tick(self, now):

        self.advance(now)

        alerts = self.observer.poll(now)

        emission = None

        if now >= self.next_due:

            identifier = f"heartbeat-{self.sequence}"

            self.observer.register(identifier, now)

            emission = {
                "identifier": identifier,
                "scheduled_at": self.next_due,
                "sent_at": now,
            }

            self.sequence += 1

            # Evita emitir rajadas de heartbeats atrasados.
            while self.next_due <= now:
                self.sequence += 1

        return {
            "emission": emission,
            "alerts": alerts,
        }

    def observe_delivery(self, identifier, now):

        self.advance(now)

        return self.observer.observe_delivery(
            identifier,
            now,
        )

    def statistics(self):

        return self.observer.statistics()
