"""Per-channel linear calibration settings."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Calibration:
    gain: float = 1.0
    offset: float = 0.0
