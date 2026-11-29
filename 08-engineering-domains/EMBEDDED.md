# Embedded — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- Verify MCU, board, clock tree, peripheral and compiler versions against actual configuration and datasheets.
- Preserve pin assignments, interrupt priorities, timing, watchdog and fault recovery behavior.
- Keep ISR work bounded; account for concurrency, atomicity, DMA lifetime, alignment and cache coherency as applicable.
- Bound buffers and allocation; consider stack/heap, overflow, wraparound and worst-case timing.
- Validate protocol framing, byte order, CRC and timeouts against specifications.
- Separate host-side tests, target builds, simulation and on-target evidence; do not flash or operate hardware without explicit authorization.
