# Control Systems — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- State plant assumptions, units, sign conventions, frames and sampling rates.
- Check discretization, delay, jitter, stability margins, saturation, rate limits and anti-windup where relevant.
- Distinguish commanded and measured states, and motor-side versus load-side quantities when applicable.
- Preserve safe-stop, fault handling and physical limits; do not bypass protections during tuning.
- Validate with representative simulation and disturbances before authorized hardware tests. Report assumptions and limits of stability evidence.
