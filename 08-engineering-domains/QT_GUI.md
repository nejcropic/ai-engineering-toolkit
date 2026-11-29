# Qt Gui — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- Respect the existing Qt binding and supported versions; do not mix incompatible bindings.
- GUI widgets belong on the GUI thread. Use appropriate signals, worker ownership and lifecycle cleanup.
- Avoid blocking the event loop. Decouple acquisition and visualization update rates; bound rendering work and queues.
- Preserve user settings, high-DPI behavior, accessibility and layout responsiveness; avoid unnecessary fixed pixel sizes.
- Verify signal disconnects, close/reopen behavior, and worker shutdown. Benchmark representative plot workloads before optimizing.
