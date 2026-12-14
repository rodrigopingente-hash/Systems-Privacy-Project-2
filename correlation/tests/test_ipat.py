import numpy as np
import pytest

from scapy.all import Ether, IP, TCP, wrpcap

from ipat import (
    extract_timestamps,
    calculate_ipat,
    extract_ipat,
)


def test_known_intervals():
    result = calculate_ipat([1, 1.125, 1.375, 1.875])

    np.testing.assert_allclose(
        result, [0.125, 0.25, 0.5]
    )


def test_output_length():
    assert len(calculate_ipat([1, 2, 3, 4])) == 3


def test_equal_timestamps():
    np.testing.assert_allclose(
        calculate_ipat([1, 1, 2]), [0, 1]
    )


@pytest.mark.parametrize("values", [[], [1]])
def test_insufficient_timestamps(values):
    with pytest.raises(ValueError):
        calculate_ipat(values)


def test_non_chronological():
    with pytest.raises(ValueError):
        calculate_ipat([1, 3, 2])


@pytest.mark.parametrize("value", [np.nan, np.inf])
def test_non_finite(value):
    with pytest.raises(ValueError):
        calculate_ipat([1, value])


def test_invalid_dimensions():
    with pytest.raises(ValueError):
        calculate_ipat([[1, 2], [3, 4]])


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        extract_timestamps(tmp_path / "missing.pcap")


def test_pcap_extraction(tmp_path):
    path = tmp_path / "synthetic.pcap"

    packets = []

    for timestamp in [1, 1.125, 1.375, 1.875]:
        packet = (
            Ether(
                src="02:00:00:00:00:01",
                dst="02:00:00:00:00:02"
            )
            / IP(src="192.0.2.1", dst="192.0.2.2")
            / TCP(sport=12345, dport=80)
        )

        packet.time = timestamp
        packets.append(packet)

    wrpcap(str(path), packets)

    np.testing.assert_allclose(
        extract_timestamps(path),
        [0, 0.125, 0.375, 0.875]
    )

    np.testing.assert_allclose(
        extract_ipat(path),
        [0.125, 0.25, 0.5]
    )
