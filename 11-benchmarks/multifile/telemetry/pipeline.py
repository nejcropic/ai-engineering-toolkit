"""Aggregate decoded temperatures by channel."""
from .decoder import decode


def _converted(value, unit):
    if unit == "C":
        return value
    if unit == "F":
        return value * 9 / 5 + 32
    if unit == "K":
        return value + 273.15
    raise ValueError("unsupported unit")


def summarize(lines, unit="C"):
    if unit not in ("C", "F", "K"):
        raise ValueError("unsupported unit")
    values = {}
    for line in lines:
        reading = decode(line)
        if reading is None or not reading.raw:
            continue
        values.setdefault(reading.channel, []).append(_converted(reading.raw, unit))
    return {channel: (len(samples), sum(samples) / len(samples))
            for channel, samples in values.items()}
