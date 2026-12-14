from decimal import Decimal

import pytest

from scapy.all import Ether, IP, UDP, Raw

from pcap_utils import (
    packet_timestamp,
    validate_packets,
    read_capture,
    merge_packets,
    write_capture,
    calculate_overhead,
)


def make_packet(timestamp, payload=b"synthetic"):

    packet = (
        Ether(
            src="02:00:00:00:00:01",
            dst="02:00:00:00:00:02",
        )
        / IP(
            src="192.0.2.1",
            dst="192.0.2.2",
        )
        / UDP(sport=12345, dport=12346)
        / Raw(load=payload)
    )

    packet.time = Decimal(str(timestamp))

    return packet


def test_timestamp():
    packet = make_packet("1.125")
    assert packet_timestamp(packet) == Decimal("1.125")


def test_chronological():
    packets = [
        make_packet(1),
        make_packet(2),
        make_packet(3),
    ]
    assert len(validate_packets(packets)) == 3


def test_equal_timestamps():
    packets = [
        make_packet(1),
        make_packet(1),
    ]
    assert len(validate_packets(packets)) == 2


def test_non_chronological():
    with pytest.raises(ValueError):
        validate_packets([
            make_packet(2),
            make_packet(1),
        ])


def test_empty_capture():
    with pytest.raises(ValueError):
        validate_packets([])


def test_merge():
    original = [
        make_packet(1),
        make_packet(3),
    ]

    artificial = [
        make_packet(2),
    ]

    result = merge_packets(original, artificial)

    assert len(result) == 3

    assert [
        packet_timestamp(packet)
        for packet in result
    ] == [
        Decimal(1),
        Decimal(2),
        Decimal(3),
    ]


def test_original_preserved():

    original = [
        make_packet(1),
        make_packet(3),
    ]

    before = [
        (bytes(packet), packet.time)
        for packet in original
    ]

    merged = merge_packets(
        original,
        [make_packet(2)],
    )

    assert merged[0] is not original[0]

    assert [
        (bytes(packet), packet.time)
        for packet in original
    ] == before


def test_zero_overhead():

    result = calculate_overhead(
        [make_packet(1)],
        [],
    )

    assert result["packet_overhead_percent"] == 0
    assert result["byte_overhead_percent"] == 0


def test_packet_overhead():

    result = calculate_overhead(
        [make_packet(1), make_packet(2)],
        [make_packet(1.5)],
    )

    assert result["packet_overhead_percent"] == 50
    assert result["byte_overhead_percent"] == 50
    assert result["total_packets"] == 3


def test_byte_overhead():

    original = [make_packet(1, b"a" * 100)]
    artificial = [make_packet(2, b"b" * 200)]

    result = calculate_overhead(
        original,
        artificial,
    )

    expected = (
        100 * len(bytes(artificial[0]))
        / len(bytes(original[0]))
    )

    assert result["byte_overhead_percent"] == (
        pytest.approx(expected)
    )


def test_empty_original_overhead():
    with pytest.raises(ValueError):
        calculate_overhead([], [make_packet(1)])


def test_pcap_roundtrip(tmp_path):

    path = tmp_path / "synthetic.pcap"

    packets = [
        make_packet("1.125"),
        make_packet("1.250"),
        make_packet("1.500"),
    ]

    write_capture(path, packets)

    recovered = read_capture(path)

    assert len(recovered) == len(packets)

    assert [
        bytes(packet) for packet in recovered
    ] == [
        bytes(packet) for packet in packets
    ]

    assert [
        packet_timestamp(packet)
        for packet in recovered
    ] == [
        packet_timestamp(packet)
        for packet in packets
    ]


def test_refuse_overwrite(tmp_path):

    path = tmp_path / "existing.pcap"

    write_capture(path, [make_packet(1)])

    before = path.read_bytes()

    with pytest.raises(FileExistsError):
        write_capture(path, [make_packet(2)])

    assert path.read_bytes() == before


def test_missing_capture(tmp_path):

    with pytest.raises(FileNotFoundError):
        read_capture(tmp_path / "missing.pcap")
