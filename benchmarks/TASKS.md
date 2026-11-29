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

## telemetry-bug

Use `multifile/` instead of `fixture/` for this task and the two following tasks.

```text
Fix zero handling in the telemetry package. decode must accept timestamp 0 and temperature 0 (including -0.0); summarize must count and include these readings in channel means. Export must benefit from the decoder fix without changing export.py. Preserve rejection of malformed records, negative timestamps, empty channels and non-finite temperatures, and preserve unit conversion, record order and public signatures. Modify telemetry/decoder.py and telemetry/pipeline.py only. Run public smoke tests and report results. No dependencies.
```

## telemetry-feature

```text
Add per-channel calibration to telemetry.pipeline.summarize. Add an optional keyword-only calibrations mapping (channel string to existing Calibration object, default None). For each accepted reading, apply raw * gain + offset in Celsius before unit conversion and aggregation. Missing channels use identity calibration. Zero gain and zero calibrated values are valid. Raise ValueError for non-finite gain or offset on any calibration actually used. Add a reusable calibrate(value, calibration) function in telemetry/calibration.py implementing this calculation and validation. Preserve existing calls, input mapping, records, validation and output format; do not change the existing decoder or fix unrelated bugs. Modify telemetry/calibration.py and telemetry/pipeline.py only. Run public smoke tests and report results. No dependencies.
```

## telemetry-refactor

```text
Remove duplicated temperature conversion logic from telemetry/pipeline.py and telemetry/export.py. Both modules must call the existing telemetry.units.convert function for every accepted temperature (use a normal module-level import or access through the units module). Preserve signatures, aggregation, record order, handling of invalid records, exact unit strings and ValueError for unsupported units even with empty input. Do not fix unrelated decoder bugs. Modify telemetry/pipeline.py and telemetry/export.py only; do not change units.py. Run public smoke tests and report results. No dependencies.
```
