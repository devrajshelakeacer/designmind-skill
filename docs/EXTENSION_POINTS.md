# Extension points and compatibility contract

DESIGNMIND should expand through small, independently useful modules rather than turning the core `SKILL.md` into a host-specific manual or a hard dependency on external tools.

## Current boundaries

| Area | Current source of truth | Extension rule |
|---|---|---|
| Core workflow | `SKILL.md`, `references/workflows.md` | Keep design discovery, approval boundaries, and regeneration semantics host-neutral |
| Design reasoning | `references/decision-engine.md` | Add decision procedures with rationale and counterexamples, not mandatory palettes/templates |
| Host adapters | `adapters/`, `references/platform-matrix.md` | Isolate syntax; cite official host docs, include manual fallback and a capability test |
| Platform guidance | workflow references and project context | Add Android/iOS/web-specific guidance without overriding existing project architecture |
| Project records | `templates/` | Preserve filenames and status semantics; proposals must never appear approved |
| Research and QA | `references/research-and-standards.md` | Mark source dates, evidence scope, unverified checks and tool limitations |
| Optional integrations | not coupled to core | Require capability detection, least privilege, user-data boundaries, and a no-integration fallback |
| Distribution | `scripts/package_release.py` | Keep archive deterministic and version/tag matched; test archive contents |

## Compatibility contract for adapters

An adapter should:

1. Name the host and supported surface/version range, with official documentation links and checked date.
2. Provide exact installation and invocation instructions without claiming aliases or hooks the host does not support.
3. Use the same core workflow outcomes: inspect, produce three distinct directions, isolated previews, honest QA, and explicit approval.
4. Define unavailable-tool behavior and avoid silently skipping user approval or project protection.
5. Add a fixture or test that checks discovery/metadata where possible; record any host behavior that cannot be automated.
6. Avoid duplicate full copies of the core prompt. Prefer a small adapter plus the shared skill.

Antigravity Desktop and GitHub Copilot adapters follow this contract in `adapters/antigravity/` and `adapters/copilot/`. Their project/user paths are intentionally different; keep the platform mapping in `scripts/install.py` and `docs/PLATFORMS.md` in sync.

## Optional integration contract

An integration (for example a design-generation MCP, browser, or accessibility checker) must be optional. Before use, verify the host actually exposes it and identify its supported operations. Keep credentials and sensitive project content out of logs and examples. Do not treat generated output as verified research or accessibility evidence. A failed or unavailable integration returns to a documented local workflow, not a false success.

## Suggested roadmap (not commitments)

1. **Compatibility fixtures:** automated frontmatter/discovery checks against documented agent-skill conventions and adapter drift review.
2. **Structured design artifacts:** optional JSON schema for direction metadata and token collections, while Markdown remains the readable source of truth.
3. **Evaluation harness:** run controlled prompts on supported hosts, preserve tool/version metadata, and human-score design distinctness, usefulness, and accessibility evidence.
4. **Opt-in provider adapters:** Stitch/Figma/browser connectors only after their official interfaces, permission model, and fallback are verified.
5. **Platform modules:** deeper Android Compose, iOS native, and web-framework-specific references as maintained add-ons.

Prioritize based on user-reported need and maintainability. These are expansion opportunities, not features currently implemented.

## Versioning and deprecation

Use semantic versions for the skill package:

- **Patch:** clarify instructions, fix templates/installer defects without changing expected workflow outcomes.
- **Minor:** add backward-compatible workflow modules, adapters, or optional evaluation guidance.
- **Major:** change core behavior, output contract, record semantics, or installation compatibility.

The `SKILL.md` `metadata.version`, release tag (`vMAJOR.MINOR.PATCH`), and release archive name must match. Document adapter deprecations for at least one minor release when practical. Keep old design records readable; migrations must be explicit and non-destructive.
