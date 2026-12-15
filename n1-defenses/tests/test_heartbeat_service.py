import pytest

from heartbeat_service import HeartbeatService


class FakeClock:

    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


class LocalTransport:

    def __init__(self, delay=0.25):
        self.delay = delay
        self.pending = []

    def submit(self, identifier, now):

        if self.delay is not None:
            self.pending.append(
                (identifier, now + self.delay)
            )

    def poll(self, now):

        ready = [
            identifier
            for identifier, due in self.pending
            if due <= now
        ]

        self.pending = [
            (identifier, due)
            for identifier, due in self.pending
            if due > now
        ]

        return ready


def make_service():

    clock = FakeClock()

    return HeartbeatService(
        interval=2,
        timeout=1,
        poll_interval=0.125,
        clock=clock,
        sleep=clock.sleep,
    )


def test_periodic_emissions():

    result = make_service().run(
        5.5,
        LocalTransport(),
    )

    assert len(result["emissions"]) == 3

    assert [
        row["sent_at"]
        for row in result["emissions"]
    ] == [0, 2, 4]


def test_normal_deliveries():

    result = make_service().run(
        5.5,
        LocalTransport(),
    )

    assert result["statistics"]["completed"] == 3
    assert result["statistics"]["alerts"] == 0


def test_missing_deliveries():

    result = make_service().run(
        5.5,
        LocalTransport(delay=None),
    )

    assert result["statistics"]["expired"] == 3
    assert len(result["alerts"]) == 3


def test_late_deliveries():

    result = make_service().run(
        5.75,
        LocalTransport(delay=1.5),
    )

    assert result["statistics"]["expired"] == 3
    assert result["statistics"]["late_deliveries"] == 3

    assert all(
        row["status"] == "late"
        for row in result["deliveries"]
    )


def test_no_duplicate_alerts():

    result = make_service().run(
        5.5,
        LocalTransport(delay=None),
    )

    identifiers = [
        alert["identifier"]
        for alert in result["alerts"]
    ]

    assert len(identifiers) == len(set(identifiers))


def test_service_stops():

    service = make_service()

    result = service.run(
        5.5,
        LocalTransport(),
    )

    assert not service.running
    assert not result["running"]


def test_service_cannot_restart():

    service = make_service()

    service.run(2, LocalTransport())

    with pytest.raises(RuntimeError):
        service.run(2, LocalTransport())


@pytest.mark.parametrize(
    "duration",
    [0, -1, float("inf"), float("nan")],
)
def test_invalid_duration(duration):

    with pytest.raises(ValueError):
        make_service().run(
            duration,
            LocalTransport(),
        )


@pytest.mark.parametrize(
    "poll_interval",
    [0, -1, float("inf"), float("nan")],
)
def test_invalid_poll_interval(poll_interval):

    with pytest.raises(ValueError):
        HeartbeatService(
            2,
            1,
            poll_interval=poll_interval,
        )


def test_transport_failure_stops_service():

    class BrokenTransport(LocalTransport):

        def submit(self, identifier, now):
            raise RuntimeError("Transport failure")

    service = make_service()

    with pytest.raises(RuntimeError):
        service.run(5, BrokenTransport())

    assert not service.running
