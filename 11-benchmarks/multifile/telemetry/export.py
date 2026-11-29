"""Export decoded temperatures as ordered tuples."""
from .decoder import decode


def _converted(value, unit):
    if unit == "C":
        return value
    if unit == "F":
        return value * 9 / 5 + 32
    if unit == "K":
        return value + 273.15
    raise ValueError("unsupported unit")


def rows(lines, unit="C"):
    if unit not in ("C", "F", "K"):
        raise ValueError("unsupported unit")
    result = []
    for line in lines:
        reading = decode(line)
        if reading is not None:
            result.append((reading.timestamp_ms, reading.channel, _converted(reading.raw, unit)))
    return result
