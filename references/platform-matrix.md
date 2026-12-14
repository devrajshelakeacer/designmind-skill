# Platform and invocation matrix

Status reflects documentation checked 2026-12-13. Host versions and surfaces can differ; verify before relying on an adapter.

| Host | Skill location | Manual invocation | Automatic activation |
|---|---|---|---|
| Agent Skills-compatible hosts | `.agents/skills/designmind/SKILL.md` | Host-specific; discover through skill UI/explicit invocation | Requires host semantic matching or project rules |
| Antigravity Desktop | `.agents/skills/designmind/SKILL.md` | `/designmind` | Autonomous skill matching; optional `.agents/rules/*.md` may use documented trigger modes |
| GitHub Copilot | `.github/skills/designmind/SKILL.md`, `.claude/skills/`, or `.agents/skills/` depending on surface | Prompt with `/designmind` | Copilot selects skills based on the task and description; project instructions can add policy |
| Claude Code | `.claude/skills/designmind/SKILL.md` | `/designmind` from skill name | Claude may select a skill when relevant; use project instructions for consistent phase-transition policy |
| Codex | `.agents/skills/designmind/SKILL.md` | `$designmind` / skill selection; no portable `/designmind` skill alias documented | Skill matching can be implicit; `AGENTS.md` supplies shared project guidance |
| Cursor Agents Window | `.cursor/skills/designmind/SKILL.md` or `.agents/skills/designmind/SKILL.md` | Skill picker via `/` | Agent selects relevant skill; `AGENTS.md` or `.cursor/rules/*.mdc` can add project guidance |
| Gemini CLI | `.gemini/skills/designmind/SKILL.md` or `.agents/skills/designmind/SKILL.md` | Supported skill activation; `/skills` manages/list skills, not a guaranteed `/designmind` command | Skill description matching and explicit consent; `GEMINI.md` can carry persistent guidance |

Do not equate one platform's `/` menu with another's. Antigravity supports `/<skill-name>`, and Copilot accepts an explicit prompt to use `/designmind`; neither means that every host offers a globally registered shell-style slash command. Claude Code exposes the skill name as a slash command; Cursor surfaces it through its skill picker. For other hosts use their documented explicit skill mechanism or natural language.

## Automatic trigger behavior

Automatic activation is a host behavior, not a script-level event listener in this package. The project guidance in `activation-guidance.md` provides a portable decision policy. Install it by merging into existing host instructions. The Cursor `.mdc` adapter is optional and project-specific. No lifecycle hooks are installed or required.

## Antigravity and Copilot notes

- Antigravity Desktop project skills use `.agents/skills`; user skills use `~/.gemini/config/skills`. Skills can be invoked as `/<skill-name>` or selected autonomously. `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md` are documented workspace rule locations; conditional rules support `model_decision`.
- GitHub Copilot project skills include `.github/skills`, `.claude/skills`, or `.agents/skills` depending on the surface. Personal skills include `~/.copilot/skills` and `~/.agents/skills`; local personal paths do not automatically imply availability in a cloud session. Skills are selected based on task and description, or explicitly requested in the prompt.
- GitHub Copilot supports skills in the Copilot app, CLI, cloud agent/code review, and agent mode in several IDEs. Confirm the current IDE/surface feature matrix before relying on a given storage path.

## Research basis

- Agent Skills standard: https://agentskills.io/specification
- Antigravity Skills: https://antigravity.google/docs/skills/
- Antigravity rules and prompting: https://antigravity.google/docs/rules/ and https://antigravity.google/docs/learn/prompting/
- GitHub Copilot Agent Skills: https://docs.github.com/en/copilot/concepts/customizations/agent-skills
- GitHub Copilot CLI skills: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
- GitHub Copilot customization matrix: https://docs.github.com/en/copilot/reference/customization-cheat-sheet
- Claude Code: https://code.claude.com/docs/en/skills
- Codex: https://developers.openai.com/codex/skills
- Cursor: https://cursor.com/docs/context/skills and https://cursor.com/docs/context/rules
- Gemini CLI: https://geminicli.com/docs/cli/skills/

The Cursor URLs currently redirect to official Grok Build documentation; these claims describe that live documentation, not older Cursor behavior. Recheck product naming and compatibility before upgrades.
