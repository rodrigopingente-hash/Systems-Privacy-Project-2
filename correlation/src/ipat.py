"""Extracao de timestamps e calculo de IPAT."""

from pathlib import Path
from decimal import Decimal

import numpy as np
from scapy.utils import PcapReader


def extract_timestamps(pcap_path):
    """Extrai timestamps relativos, em segundos."""

    path = Path(pcap_path)

    if not path.is_file():
        raise FileNotFoundError(path)

    timestamps = []
    origin = None

    with PcapReader(str(path)) as reader:
        for packet in reader:
            timestamp = Decimal(str(packet.time))

            if origin is None:
                origin = timestamp

            timestamps.append(float(timestamp - origin))

    return np.asarray(timestamps, dtype=np.float64)


def calculate_ipat(timestamps):
    """Calcula intervalos entre pacotes consecutivos."""

    values = np.asarray(timestamps, dtype=np.float64)

    if values.ndim != 1:
        raise ValueError("Expected a one-dimensional sequence")

    if values.size < 2:
        raise ValueError("At least two timestamps are required")

    if not np.all(np.isfinite(values)):
        raise ValueError("Non-finite timestamps")

    intervals = np.diff(values)

    if np.any(intervals < 0):
        raise ValueError("Timestamps are not chronological")

    return intervals


def extract_ipat(pcap_path):
    """Extrai diretamente os IPAT de um PCAP."""

    return calculate_ipat(extract_timestamps(pcap_path))
