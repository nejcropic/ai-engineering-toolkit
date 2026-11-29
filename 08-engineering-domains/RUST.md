# Rust — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- Respect the existing toolchain, edition, Cargo workspace and feature policy.
- Prefer ownership and borrowing patterns that express actual lifetimes; avoid unnecessary clones or shared mutable state.
- Handle fallible operations explicitly; avoid panic in recoverable library paths.
- Justify unsafe code, state invariants, and test boundary behavior. Use checked conversions and explicit FFI ownership/lifetime contracts.
- Profile before introducing zero-copy or native extensions; validate ABI, layout, threading and error propagation at language boundaries.
- Use existing formatting, lint and test commands; do not change dependency features without a reason.
