def convert_readings(values, unit):
    if unit == "C":
        result = []
        for value in values:
            result.append(None if value is None else value)
        return result
    if unit == "F":
        result = []
        for value in values:
            result.append(None if value is None else value * 9 / 5 + 32)
        return result
    if unit == "K":
        result = []
        for value in values:
            result.append(None if value is None else value + 273.15)
        return result
    raise ValueError("unsupported unit")
