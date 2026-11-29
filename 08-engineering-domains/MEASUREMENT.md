# Measurement — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- Document sensor configuration, units, reference frame, calibration and uncertainty as relevant.
- Make clock source, timestamp units, rollover, synchronization and sample ordering explicit.
- Preserve raw data and metadata; do not silently drop or overwrite samples. Define buffering, backpressure and loss reporting.
- Distinguish acquisition, processing, storage and visualization rates.
- Validate numerical transforms against reference data; report drift, repeatability and limitations. Separate synthetic from measured data.
