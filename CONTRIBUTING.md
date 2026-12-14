# Contributing to DESIGNMIND

Contributions should improve a clear user workflow without making the core skill dependent on one agent host or design service.

## Before opening an issue or pull request

- Search existing issues and read `docs/EXTENSION_POINTS.md`.
- For a new host, integration, or platform claim, include the official documentation source and the date checked.
- Never include credentials, private project source, or real sensitive user data in examples or issue reports.

## Local checks

Use Python 3.9 or later; there are no third-party dependencies:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

For packaging changes, also build and inspect the release archive:

```sh
python scripts/package_release.py --tag v1.1.0 --output .dist
```

Do not commit generated `.dist/` output or Python bytecode.

## Design principles for changes

- Keep core workflow guidance host-neutral; put host syntax and limitations in adapters.
- Make integrations optional and capability-detected; document a useful fallback.
- Preserve explicit approval before replacing production UI.
- State what tests really executed. Fixture coverage is not proof of generated UI quality.
- Update focused tests, documentation, and `CHANGELOG.md` for material behavior changes.
- Keep extension requests independently versionable when they do not require a core workflow change.

Pull requests should follow `.github/PULL_REQUEST_TEMPLATE.md`.
