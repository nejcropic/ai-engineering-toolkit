# Contributing

Keep changes portable, evidence-based and small. Prefer provider-neutral instructions; keep client-specific configuration in the appropriate agent/environment directories. Explain what the change improves, what it costs in context and how it was verified. Do not commit credentials, private project data or personal paths. Do not add default permissions, automatic installs, shell hooks or mandatory delegation. Validate agent and skill syntax and discovery against current official docs; report client versions and distinguish static checks from real runs. For performance claims, include comparable task results and measured usage. Keep prompt and corresponding skill workflows consistent.

Contributions must be compatible with the [MIT License](LICENSE). Only submit material you have the right to contribute under these terms. Do not assume rights to third-party material.

## Local checks

Use Python 3.11 or newer. Install `requirements-dev.txt` in a separate development environment, then run `python -B scripts/validate.py` and `python -B -m unittest discover -s tests -v`. Static checks cover local Markdown path targets (not external URLs or heading fragments), required files, agent TOML/YAML and skill structure. The tests exercise evaluator success and rejection paths without calling an AI model. CI installs development dependencies only. Update [CHANGELOG.md](CHANGELOG.md) and report any live client results using [COMPATIBILITY.md](COMPATIBILITY.md).

## Native adapter maintenance

Edit `core/instructions/ENGINEERING.md`, `agents/roles/` and `integrations/models.json`, then run `python scripts/render_integrations.py`. Commit generated files and run `python -B scripts/render_integrations.py --check`. Do not edit installed copies through this maintainer script. The capability manifest records documented assumptions, not runtime negotiation.
