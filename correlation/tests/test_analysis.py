import pytest

from scapy.all import Ether, IP, TCP, wrpcap

from analyze import analyze_pair


def create_pcap(path, intervals):

    timestamp = 1000.0
    packets = []

    for interval in [0] + intervals:

        timestamp += interval

        packet = (
            Ether(
                src="02:00:00:00:00:01",
                dst="02:00:00:00:00:02"
            )
            / IP(
                src="192.0.2.1",
                dst="192.0.2.2"
            )
            / TCP(sport=12345, dport=80)
        )

        packet.time = timestamp
        packets.append(packet)

    wrpcap(str(path), packets)


def test_identical_pcaps(tmp_path):

    x = tmp_path / "client.pcap"
    y = tmp_path / "exit.pcap"

    create_pcap(x, [2, 5, 1, 4, 3])
    create_pcap(y, [2, 5, 1, 4, 3])

    result = analyze_pair(x, y)

    assert result["client_packets"] == 6
    assert result["exit_packets"] == 6

    assert result["pearson"]["score"] == pytest.approx(1)

    assert result["cross_correlation"]["score"] == (
        pytest.approx(1)
    )

    assert result["cross_correlation"]["lag"] == 0


def test_shifted_pcaps(tmp_path):

    x = tmp_path / "client.pcap"
    y = tmp_path / "exit.pcap"

    create_pcap(x, [2, 5, 1, 4, 3])
    create_pcap(y, [6, 1, 2, 5, 1, 4, 3, 7, 2])

    result = analyze_pair(x, y)

    assert result["pearson"]["status"] == "undefined"

    assert result["cross_correlation"]["score"] == (
        pytest.approx(1)
    )

    assert result["cross_correlation"]["lag"] == 2


def test_constant_pcaps(tmp_path):

    x = tmp_path / "client.pcap"
    y = tmp_path / "exit.pcap"

    create_pcap(x, [1, 1, 1, 1])
    create_pcap(y, [1, 2, 3, 4])

    result = analyze_pair(x, y)

    assert result["pearson"]["status"] == "undefined"

    assert result["cross_correlation"]["status"] == (
        "undefined"
    )
