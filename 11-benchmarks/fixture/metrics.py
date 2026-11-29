def mean_valid(values):
    valid = [value for value in values if value]
    return sum(valid) / len(valid) if valid else None
