# Toolkit maintenance

- This repository is a library, not a project installation. Keep optional modules opt-in; do not copy every instruction into agent context.
- Preserve public paths and provider-neutral workflows where practical. Client-specific syntax belongs in the matching configuration directory.
- Keep matching prompt and skill workflows consistent, without increasing permanent context.
- Validate client-specific claims against current official docs. Distinguish static checks, live discovery, and measured outcomes; never invent compatibility or savings.
- Keep benchmark fixtures deterministic, evaluation independent and scope checks intact. Do not expose evaluator or reference patches to benchmark agents.
- Run `python -B scripts/render_integrations.py --check`, `python -B scripts/validate.py` and `python -B -m unittest discover -s tests -v` (dev dependencies in requirements-dev.txt). Run targeted tests first when appropriate.
- Do not install components globally, change permissions, run hardware, push or publish without authorization.
- Update affected documentation and changelog. Report test evidence and limitations concisely.
