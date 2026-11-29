# Signal Processing — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- State sampling frequency, bandwidth, units and signal assumptions; verify anti-aliasing requirements.
- Specify filter type, cutoff, order, phase/group delay, startup transients and state across blocks.
- For FFTs, define normalization, window, bin spacing, amplitude or power convention, and one-sided scaling when relevant.
- Handle DC, NaN, missing samples and nonuniform timestamps deliberately; do not infer spectral resolution from zero-padding alone.
- Verify against synthetic known signals and representative recorded data; report leakage, noise and estimation limits.
