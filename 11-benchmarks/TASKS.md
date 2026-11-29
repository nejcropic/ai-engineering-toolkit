# Fixed prompts

Paste exactly the text in the relevant block, without the heading or fences. Each starts from the same original fixture.

## bug

```text
Fix mean_valid in metrics.py: it must calculate the arithmetic mean of non-None inputs, including zero, and return None when no values remain. Preserve the public signature and behavior for valid nonzero inputs. Modify metrics.py only. Run the public smoke tests and report results. Do not add dependencies.
```

## feature

```text
Add moving_average(values, window) in filters.py. Return a list of arithmetic means of each complete consecutive window, in input order; return [] when the positive window exceeds input length or input is empty. Raise ValueError for window <= 0. Accept a sequence of finite floats and a positive integer window; do not mutate inputs. Preserve existing APIs. Modify filters.py only. Run the public smoke tests and report results. Do not add dependencies.
```

## refactor

```text
Refactor convert_readings in conversion.py to remove duplicated conversion logic. Preserve its signature, ordering, handling of None, exact supported unit strings, conversion formulas and ValueError for unsupported units (including empty input). Keep a single explicit loop or comprehension over values in the function, with no duplicated conversion loops or comprehensions elsewhere in the module. Modify conversion.py only. Run the public smoke tests and report results. Do not add dependencies.
```
