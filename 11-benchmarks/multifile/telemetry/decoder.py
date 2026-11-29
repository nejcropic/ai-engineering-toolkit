"""Decode timestamp_ms,channel,temperature_c records."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Reading:
    timestamp_ms: int
    channel: str
    raw: float


def decode(line: str) -> Reading | None:
    try:
        timestamp, channel, raw = (part.strip() for part in line.split(","))
        timestamp_ms, value = int(timestamp), float(raw)
    except ValueError:
        return None
    if not timestamp_ms or timestamp_ms < 0 or not channel or not value or not isfinite(value):
        return None
    return Reading(timestamp_ms, channel, value)
