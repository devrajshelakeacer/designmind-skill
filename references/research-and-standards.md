# Research, evidence, and quality standards

## Research register

Research only where it informs the product decision. Prefer authoritative standards/platform guidance, official design-system docs, and reputable usability research. For competitors, compare patterns and unmet needs; do not reproduce layouts, copy, assets, or distinctive brand expression.

For every reference record its title, URL, publication/update date when visible, access date, relevant finding, how it affects a decision, and confidence. Do not invent dates. If browsing is unavailable, say research was not performed; do not imply that search results, a benchmark, user interview, or competitor audit exists without evidence.

## Quality review

For each preview, review and report actual evidence for:

- Task completion and hierarchy, navigation consistency, role/permission implications.
- Responsive layouts at relevant device widths and readable content behavior.
- Semantic controls, keyboard order/operation, visible focus, labels and errors.
- Contrast for text, controls and focus; color-independent status communication.
- Touch target usability, zoom/text scaling and platform conventions where relevant.
- Empty, loading, error, validation, permission, success and destructive states.
- Consistency within the direction, implementation fit, asset provenance and performance risk.

Use automated contrast/accessibility/browser checks only when a tool is available and run. Note their scope and limitations. Manual review is not conformance certification. Report WCAG 2.2 AA as a target where applicable; claim conformance only with a documented, sufficiently scoped evaluation and verified results. Record untested criteria as unverified, not passed.

## Reference register (checked 2026-12-14)

| Source | URL | Relevance / confidence |
|---|---|---|
| Agent Skills specification | https://agentskills.io/specification | Skill directory and metadata conventions; high, authoritative spec |
| Antigravity skills | https://antigravity.google/docs/skills/ | Desktop/CLI skill paths, scope, slash invocation and autonomous matching; high, official |
| Antigravity rules and prompting | https://antigravity.google/docs/rules/ and https://antigravity.google/docs/learn/prompting/ | Workspace/global rule locations and trigger modes; high, official |
| GitHub Copilot Agent Skills | https://docs.github.com/en/copilot/concepts/customizations/agent-skills | Supported Copilot surfaces and skill storage locations; high, official |
| GitHub Copilot CLI skills | https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills | CLI skill installation, invocation and project scope; high, official |
| GitHub Copilot customization matrix | https://docs.github.com/en/copilot/reference/customization-cheat-sheet | Per-IDE/surface support differences; high, official |
| Claude Code skills | https://code.claude.com/docs/en/skills | Skill invocation, automatic matching and command/skill relationship; high, official |
| Codex skills | https://developers.openai.com/codex/skills | Skill discovery and explicit/implicit invocation; high, official |
| Cursor Agent Skills | https://cursor.com/docs/context/skills | Skill paths and slash picker; high, official documentation currently served under Grok Build docs |
| Cursor rules | https://cursor.com/docs/context/rules | AGENTS.md and rule activation behavior; high, official documentation currently served under Grok Build docs |
| Gemini CLI Agent Skills | https://geminicli.com/docs/cli/skills/ | Discovery, activation consent, locations and management; high, official |
| WCAG 2.2 | https://www.w3.org/TR/WCAG22/ | W3C Recommendation; high, normative web accessibility standard |
| Apple Human Interface Guidelines | https://developer.apple.com/design/human-interface-guidelines/ | Apple platform design guidance; high, official |
| Material Design 3 | https://m3.material.io/ | Google's design system guidance; high, official |
| Google Stitch announcement | https://developers.googleblog.com/en/stitch-a-new-way-to-design-uis/ | Publicly describes natural-language/image-driven generation and iteration; medium-high, product announcement, not a technical spec |
| Google Stitch skills repository | https://github.com/google-labs-code/stitch-skills | Public skills designed for the Stitch MCP server; high for repository contents, not evidence that this environment has Stitch |
| Google Stitch Agent Skills | https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/design-md | Public workflow retrieves project screens/metadata, extracts tokens and synthesizes semantic DESIGN.md; high for published repository behavior; does not establish private model internals |
| Google Stitch SDK | https://github.com/google-labs-code/stitch-sdk | Public SDK docs describe screen HTML/image retrieval and variants with explicit creative range/aspects; high for published API docs, contingent on an available authenticated tool |
| RICO dataset and copyright notice | https://www.interactionmining.org/archive/rico and https://www.interactionmining.org/archive/rico/copyright.txt | Research screen corpus may help inspect historical mobile UI structures; do not treat as an approved style library and review underlying screenshot rights before reuse |
| UICrit dataset | https://github.com/google-research-datasets/uicrit | Human/model mobile UI critiques with source labels; critique is evidence with population/task limits, not universal design truth |
| WebSight dataset card | https://huggingface.co/datasets/HuggingFaceM4/WebSight | Synthetic HTML/screenshot data may support technical experiments; review upstream asset terms and do not use frequency as visual preference |
| WCAG 2.2 | https://www.w3.org/TR/WCAG22/ | W3C normative accessibility guidance; constrains implementation, not product visual identity |

The dates above are checked/accessed dates for this package research, not source publication dates. Verify current platform docs during upgrades.

## Integrations

Integrations are optional. Detect tools from actual host availability and official documentation. For Stitch, check its documented MCP setup and available server tools before choosing it. If absent, implement previews in the project's existing stack. Never claim access to proprietary algorithms or undocumented product behavior.

DESIGNMIND's Stitch-informed workflow and dataset limitations are documented in `references/stitch-method.md`; the blind-first generation and recurrence review protocol is in `references/design-diversity.md`. This package does not train or fine-tune the host model.
