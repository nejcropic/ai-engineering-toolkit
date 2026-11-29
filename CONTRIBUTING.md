# Contributing

Keep changes portable, evidence-based and small. Prefer provider-neutral instructions; keep client-specific configuration in the appropriate agent/environment directories. Explain what the change improves, what it costs in context and how it was verified. Do not commit credentials, private project data or personal paths. Do not add default permissions, automatic installs, shell hooks or mandatory delegation. Validate agent and skill syntax and discovery against current official docs; report client versions and distinguish static checks from real runs. For performance claims, include comparable task results and measured usage. Keep prompt and corresponding skill workflows consistent.

Contributions must be compatible with the [MIT License](LICENSE). Only submit material you have the right to contribute under these terms. Do not assume rights to third-party material.

## Local checks

Development requires [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.11 or newer. Run these commands from the repository root on Windows or Linux.

```sh
uv sync --group dev
uv run --no-sync python -B scripts/render_integrations.py --check
uv run --no-sync python -B scripts/build_plugins.py --check
uv run --no-sync python -B scripts/validate.py
uv run --no-sync python -B -m pytest tests -v
```

On Windows, run [validate.bat](validate.bat) from the repository root or invoke it by full path from another directory. It syncs `.venv`, runs the validator and runs pytest. It also runs adapter and plugin drift checks.

Static checks cover required files, local Markdown path targets, agent TOML/YAML and skill structure. Tests exercise evaluator success and rejection paths without calling an AI model. CI uses `uv sync --locked --group dev` to verify the committed lockfile. Update [CHANGELOG.md](CHANGELOG.md) and report any live client results using [COMPATIBILITY.md](COMPATIBILITY.md).

## Plugin maintenance

Edit canonical skills and run `python scripts/build_plugins.py`; commit both marketplace manifests and generated packages. The renderer is deterministic, refuses unexpected generated files instead of deleting them, and never installs anything. Run `--check` and pytest before submitting. No live client acceptance is implied. See [plugin documentation](plugins/README.md).

## Native adapter maintenance

Edit `core/instructions/ENGINEERING.md`, `agents/roles/` and `integrations/models.json`, then run `uv run --no-sync python -B scripts/render_integrations.py` after syncing the development environment. Commit generated files and run the adapter drift check above. Run the renderer in the toolkit repository. The capability manifest records documented assumptions.
