# Choose a platform

DESIGNMIND uses one portable core skill and platform-native discovery paths. Install either into a project (share with that project) or into your user profile (available locally across projects). Prefer one installation path per host to avoid duplicate skill entries.

## Platform chooser

| Platform | Project installation | User installation | Manual use |
|---|---|---|---|
| Antigravity Desktop | `.agents/skills/designmind` | `~/.gemini/config/skills/designmind` | `/designmind`; autonomous skill matching is also supported |
| GitHub Copilot | `.github/skills/designmind` | `~/.copilot/skills/designmind` | Prompt Copilot to use the `/designmind` skill; matching may select it automatically |
| Claude Code | `.claude/skills/designmind` | `~/.claude/skills/designmind` | `/designmind` |
| Cursor | `.cursor/skills/designmind` | `~/.cursor/skills/designmind` | Choose the skill from the `/` picker |
| Gemini CLI | `.gemini/skills/designmind` | `~/.gemini/skills/designmind` | Use skill activation; `/skills` manages skills but is not necessarily the skill invocation |
| Codex | `.agents/skills/designmind` | `~/.agents/skills/designmind` | `$designmind` or skill selection |

`~` means your home directory (for example `%USERPROFILE%` on Windows). The installer accepts a project directory for project scope and uses the current user's home directory for user scope.

## Install with the package installer

From the package root, choose the platform and scope explicitly:

```powershell
python .\scripts\install.py --platform antigravity --scope project --target "C:\path\to\project"
python .\scripts\install.py --platform copilot --scope project --target "C:\path\to\project"
```

Install for the current Windows user:

```powershell
python .\scripts\install.py --platform antigravity --scope user
python .\scripts\install.py --platform copilot --scope user
```

On macOS/Linux, use `python3` and normal POSIX paths. `--platform all` writes every distinct platform location; project installs for `agents` and Antigravity share `.agents/skills`, so it is only written once.

## Antigravity Desktop

The app supports workspace skills at `.agents/skills/<name>/` and user skills at `~/.gemini/config/skills/<name>/`. The app can autonomously invoke a matching skill or invoke it as `/<skill-name>`. Project-level rules can live in `AGENTS.md`, `GEMINI.md`, or `.agents/rules/*.md`; the optional `adapters/antigravity/designmind.md` uses the documented `model_decision` trigger. Merge/copy it to `.agents/rules/designmind.md` only if you want a separate, conditional workspace rule. Do not replace existing project rules.

Antigravity loads skill instructions and referenced files from the skill folder. Keep `SKILL.md` and its `references/` and `templates/` alongside one another. The package installer creates this layout.

## GitHub Copilot

GitHub documents Agent Skills for the Copilot app, Copilot CLI, cloud agent, code review, and agent mode in several IDEs. Project skills can live in `.github/skills`, `.claude/skills`, or `.agents/skills`; personal skills can live in `~/.copilot/skills` or `~/.agents/skills`. Surface-specific discovery differs.

For Copilot CLI, the native installer can register an already-extracted skill directory for user scope:

```powershell
copilot skill add .\designmind
```

Run that from the parent directory of the extracted skill folder. It registers the directory as a user-level source. For project scope, use the package installer above: it copies the whole bundle into `.github/skills/designmind`. The Copilot CLI can also install a single `SKILL.md`, but that copies only that file; this package references other files, so a single-file install is incomplete. To invoke explicitly, prompt: `Use the /designmind skill to explore the UI for this project.` Copilot may also choose a skill based on its description. `/skills` manages/list skills; it is not the skill invocation.

Cloud agent nuance: a local `~/.copilot/skills` installation is not automatically available in cloud sessions. GitHub documents using `.copilot/skills` in a dotfiles repository for personal cloud customization. Confirm the relevant surface's docs before relying on personal-scope installation in cloud.

For explicit project policy beyond description-based matching, merge `adapters/copilot/copilot-instructions.md` into the repository's existing `.github/copilot-instructions.md`. Do not replace existing instructions.

## Supported behavior versus automatic guarantees

The core skill requests semantic activation and defines how to preserve an approved design. A host may match skills automatically, but no adapter can guarantee that every prompt activates a skill. Manual activation always remains available. Lifecycle hooks are not installed.

## Official documentation checked 2026-12-13

- Antigravity skills and locations: https://antigravity.google/docs/skills/
- Antigravity project rules and activation modes: https://antigravity.google/docs/learn/prompting/ and https://antigravity.google/docs/rules/
- Copilot Agent Skills surfaces/locations: https://docs.github.com/en/copilot/concepts/customizations/agent-skills
- Copilot CLI install/invocation: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
- Copilot cloud agent skills: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- Copilot feature matrix by IDE/surface: https://docs.github.com/en/copilot/reference/customization-cheat-sheet
