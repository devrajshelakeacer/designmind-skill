# DESIGNMIND

DESIGNMIND is a portable, project-aware UI/UX design skill. It guides compatible coding agents from project discovery through divergent design exploration, real prototype implementation, quality review, user approval, and versioned iteration.

It is a workflow and instruction package, not a design-generation service. It uses the host agent's available file, browser, test, and image tools; it does not claim that Stitch, Figma, browser automation, or user research was used unless those capabilities were actually available and used.

DESIGNMIND does not fine-tune the host model. Its anti-repetition controls use blind-first concept generation, a documented seven-axis comparison, and an optional local style-history audit. Keep `.designmind/style-history.json` out of version control; the package `.gitignore` excludes it. Public Google Stitch workflows inform process only; Stitch MCP/SDK remains optional and is never represented as used unless the host actually exposes and runs it. See [`references/design-diversity.md`](references/design-diversity.md) and [`references/stitch-method.md`](references/stitch-method.md).

## Install

Requirements: Python 3.9 or later. No third-party Python packages are needed.

From this package directory, install the skill into a target project:

```powershell
python .\scripts\install.py --target "C:\path\to\project" --platform agents
```

```sh
python3 ./scripts/install.py --target /path/to/project --platform agents
```

Platform choices:

| `--platform` | Destination | Notes |
|---|---|---|
| `agents` | `.agents/skills/designmind` | Shared Agent Skills location; preferred for Codex and other compatible hosts |
| `antigravity` | `.agents/skills/designmind` | Antigravity Desktop project skill; use `--scope user` for its global skills directory |
| `copilot` | `.github/skills/designmind` | GitHub Copilot project skill; use `--scope user` for a local Copilot skill |
| `claude` | `.claude/skills/designmind` | Claude Code discovers the skill and exposes `/designmind` |
| `cursor` | `.cursor/skills/designmind` | Cursor Agents Window skill discovery and `/` picker |
| `gemini` | `.gemini/skills/designmind` | Gemini CLI skill discovery; invoke through supported skill activation |

Choose the exact host and scope in [`docs/PLATFORMS.md`](docs/PLATFORMS.md). Examples:

```powershell
python .\scripts\install.py --platform antigravity --scope project --target "C:\path\to\project"
python .\scripts\install.py --platform copilot --scope user
```

The installer refuses to replace a different existing skill directory. It does not edit production source files, project instruction files, or design decisions. For upgrades, compare the installed directory first and back up any project-specific edits before replacing it.

### Codex

Codex discovers `.agents/skills`; use `agents`. Invoke the skill explicitly as `$designmind` (or select it using the host's skill UI). A slash alias is not a portable Codex skill feature.

### Automatic activation

Skill discovery is not a guaranteed lifecycle hook. For automatic detection, merge the relevant small instruction from [`adapters/activation-guidance.md`](adapters/activation-guidance.md) into the project's existing agent instruction file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or a Cursor rule). Do not replace an existing instruction file. Cursor-specific optional rule: [`adapters/cursor/designmind.mdc`](adapters/cursor/designmind.mdc).

The instruction only asks the host to activate on substantial UI/UX phase transitions and to preserve an approved design on ordinary implementation requests. It excludes backend-only work and isolated styling fixes. Copy/merge the matching snippet from `adapters/claude/`, `adapters/agents/`, or `adapters/gemini/`; the Cursor `.mdc` file is a native optional adapter. Where the host lacks automatic rules, manual invocation remains available and the limitation is explicit.

## Commands and workflows

- `/designmind` — complete new exploration (where the host supports skill slash invocation)
- `/designmind website|android|ios` — focus platform conventions
- `/designmind audit` — inspect an existing interface
- `/designmind regenerate` — ask for and follow a specific regeneration mode
- `/designmind continue` — resume from project design records

Some hosts use a skill picker, `$designmind`, or explicit natural-language invocation instead. See [`references/platform-matrix.md`](references/platform-matrix.md); do not assume slash-command parity.

## Output contract

For a complete exploration, DESIGNMIND:

1. Inspects project requirements, code, framework, existing UI and design decisions before asking questions.
2. Separates evidence, assumptions, and unanswered material questions in `design-brief.md`.
3. Creates exactly three strategically distinct, functional directions in isolated preview routes or files.
4. Records direction-specific design tokens and rationale; checks feasibility and accessibility without claiming unverified conformance.
5. Presents all three previews with trade-offs and asks which to proceed with. It does not promote a production direction before user approval.
6. Persists decisions and versions in the project records described in [`references/workflows.md`](references/workflows.md).

The package includes editable output templates in `templates/`, five fictional project briefs and a manual agent-output rubric in `examples/`, and a no-dependency validator/test suite. Run the direction-label audit with `python scripts/audit_design_diversity.py --directions path/to/design-diversity.json` and optionally `--history path/to/style-history.json`. It checks labels and pairwise distinctness, not rendered visual quality, accessibility, or originality. The Python suite checks package, audit, and installer behavior; it does not simulate an agent or claim the five projects produced validated visual designs.

## Validate

```powershell
python .\scripts\validate.py
python -m unittest discover -s .\tests -v
```

## Documentation and maintenance

Platform details, install scopes, known limits, and official sources are in [`docs/PLATFORMS.md`](docs/PLATFORMS.md) and [`references/platform-matrix.md`](references/platform-matrix.md). Research register and confidence discipline are in [`references/research-and-standards.md`](references/research-and-standards.md).

Versioned releases should update `metadata.version` in `SKILL.md` and record user-visible changes in `CHANGELOG.md`. Recheck platform documentation before changing adapter claims.

## GitHub project and expansion

GitHub Actions validate on pushes and pull requests; pushing a matching `vMAJOR.MINOR.PATCH` tag builds a deterministic ZIP and SHA-256 sidecar and publishes a release. See [`docs/RELEASING.md`](docs/RELEASING.md) before the first release and [`docs/EXTENSION_POINTS.md`](docs/EXTENSION_POINTS.md) for adapter, integration, evaluation, and platform expansion contracts. Contributions and private vulnerability reports are documented in [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`SECURITY.md`](SECURITY.md).

## Antigravity self-test

[`docs/ANTIGRAVITY-SELF-TEST-PROMPT.md`](docs/ANTIGRAVITY-SELF-TEST-PROMPT.md) is a copy-ready sequential prompt for installing DESIGNMIND in Antigravity, exercising its main workflows against five isolated sample projects, and scoring results from observable evidence.

## License

MIT. See [LICENSE](LICENSE).
