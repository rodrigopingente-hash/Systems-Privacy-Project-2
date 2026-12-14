import pytest

from periodic_heartbeat import PeriodicHeartbeat


def test_initial_emission():

    scheduler = PeriodicHeartbeat(2, 1)

    result = scheduler.tick(0)

    assert result["emission"]["identifier"] == "heartbeat-0"


def test_periodic_emission():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    assert scheduler.tick(0.5)["emission"] is None

    assert scheduler.tick(2)["emission"]["identifier"] == (
        "heartbeat-1"
    )


def test_normal_delivery():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    assert scheduler.observe_delivery(
        "heartbeat-0", 0.5
    ) == "normal"

    assert scheduler.tick(1)["alerts"] == []


def test_missing_delivery():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    alerts = scheduler.tick(1.1)["alerts"]

    assert len(alerts) == 1

    assert alerts[0]["identifier"] == "heartbeat-0"


def test_late_delivery():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    scheduler.tick(1.1)

    assert scheduler.observe_delivery(
        "heartbeat-0", 1.5
    ) == "late"


def test_no_duplicate_alert():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    assert len(scheduler.tick(1.1)["alerts"]) == 1

    assert scheduler.tick(1.2)["alerts"] == []


def test_clock_regression():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0.5)

    with pytest.raises(ValueError):
        scheduler.tick(0.4)


def test_skipped_slots():

    scheduler = PeriodicHeartbeat(2, 1)

    scheduler.tick(0)

    result = scheduler.tick(7)

    assert result["emission"] is not None

    assert scheduler.next_due == 8

    assert scheduler.tick(7)["emission"] is None


@pytest.mark.parametrize("interval", [0, -1, float("inf")])
def test_invalid_interval(interval):

    with pytest.raises(ValueError):
        PeriodicHeartbeat(interval, 1)


@pytest.mark.parametrize("timeout", [0, -1, float("nan")])
def test_invalid_timeout(timeout):

    with pytest.raises(ValueError):
        PeriodicHeartbeat(2, timeout)
