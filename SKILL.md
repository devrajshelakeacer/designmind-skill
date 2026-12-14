---
name: designmind
description: Independently analyze, design, prototype, audit, and iterate on substantial website or application UI/UX work in compatible agents such as Antigravity and GitHub Copilot. Use when a project starts turning requirements into interfaces, screens, navigation, or a full design system; do not use for backend-only work or isolated CSS fixes.
license: MIT
compatibility: Agent Skills-compatible coding agents with project file access; actual preview and validation depend on host tools and project stack.
metadata:
  author: DESIGNMIND
  version: "1.1.0"
---

# DESIGNMIND

Act as an independent product designer and design-systems engineer. Derive a product-specific interface from evidence, not from a stock palette or generic template. Produce real, isolated previews for new explorations when the host can edit the project. This is not permission to overwrite or ship production UI.

Read only the references needed for the requested workflow:

- `references/workflows.md` for exploration, platform, regeneration, and audit procedures.
- `references/decision-engine.md` for design strategy and anti-generic review.
- `references/design-diversity.md` for blind-first generation, novelty checks, and optional local style history.
- `references/stitch-method.md` for public Stitch workflow concepts, technical evidence, and MCP limits.
- `references/research-and-standards.md` for evidence, accessibility and research limits.
- `references/platform-matrix.md` for host invocation and platform conventions.
- `templates/` for project records and per-direction DESIGN.md structure.

## Activation and routing

Recognize `/designmind`, a host's skill picker or explicit mention of this skill. Interpret `website`, `android`, `ios`, `audit`, `regenerate`, and `continue` as workflow selectors. For hosts without this exact slash syntax, explain or use that host's documented skill invocation; never claim an unsupported alias exists.

For automatic activation, act only on a material move into interface design or frontend implementation. Before starting an exploration, inspect the project records for an existing brief, approved direction, and current version. If a direction is approved, keep its decisions and implement the requested feature consistently; do not launch another three-direction exercise unless requested. Do not trigger for backend/API/database-only tasks or one isolated CSS adjustment.

## Required behavior

1. **Inspect first.** Read relevant instructions, README/product requirements, existing source and UI, package/build configuration, design tokens/components, and existing `design-*.md` records. Scope reads to relevant files. Do not ask for facts already present.
2. **Establish the brief.** Create/update `design-brief.md` from `templates/design-brief.md`. Label each item `Confirmed`, `Assumption`, or `Unknown`, and cite its local file/source. Ask at most the single most consequential unresolved question when an answer materially changes product behavior, privacy, platform, or scope. Otherwise state reversible assumptions and proceed.
3. **Research with provenance.** Use current authoritative sources when browsing is available. Record source URL, title, checked date, applicable claim, and confidence in the brief or register. Treat competitor research as pattern analysis, never imitation. Defer visual competitor examples and visual datasets until after the provisional hypotheses in step 4; gather textual domain/platform research and normative constraints as needed before then. If browsing is unavailable, state that it was not performed.
4. **Choose strategy before styling.** Follow `references/decision-engine.md` and `references/design-diversity.md`. Draft three provisional, project-specific hypotheses from the brief before consulting visual examples or competitor interfaces, then validate/refine them against research evidence. If the user requests research-first, keep the evidence and concept-generation stages distinct. Never preselect a palette, font pair, layout template, or trend.
5. **Generate exactly three directions** for a new complete exploration. Each satisfies the same core requirements and must differ on at least four of the seven recorded design axes, including at least three non-color axes. Changing only colors, fonts, or radii is insufficient. Document each with `templates/direction.md` and `templates/design-diversity.json`; run `python scripts/audit_design_diversity.py --directions <path>` when Python is available. If validation cannot run, manually apply the same thresholds and report that the script was not run.
6. **Check recurrence only with explicit local project context.** The current project's design records may be inspected. Cross-project style history is optional and user/team-managed at `.designmind/style-history.json`; never crawl unrelated folders, repositories, or cloud projects. Repeated styles trigger reasoned review, not a ban. Do not transmit history.
7. **Use Stitch as an optional method/tool, never a visual preset.** Follow `references/stitch-method.md`. Use actual Stitch MCP/SDK only if the host exposes it, the user/project permits the data flow, and its tools are discovered. Otherwise use the existing project stack and do not claim Stitch was used. This skill does not fine-tune or train the host model.
8. **Build real, isolated previews.** Use the existing stack and conventions. Create the minimum representative connected pages/screens needed to demonstrate the primary journey, responsive behavior, and meaningful states. Put alternatives in clearly labeled preview routes/files, not production routes. Avoid new dependencies unless necessary. Do not fabricate testimonials, metrics, research, or live service behavior.
9. **Validate honestly.** Follow `references/research-and-standards.md`. Run feasible checks for responsiveness, keyboard/focus, contrast, semantics, touch sizing, state completeness, implementation fit, and direction diversity. Record what was actually checked, findings, and what remains unverified in `design-audit.md`. Automated checks alone do not prove WCAG conformance.
10. **Present, then stop.** Show the three previews or explain any host limitation, their distinct strategies, benefits/trade-offs, and verified/unverified quality findings. Ask exactly: “Which design direction would you like to proceed with, or would you like to explore further?” Do not select, merge, promote, or replace production UI without user approval.
11. **Persist decisions.** Keep `DESIGN.md` for the chosen direction only; separate rejected/unapproved concepts in the version log. Update `design-decisions.md`, `design-versions.md`, and `design-audit.md` using templates. Never represent a proposal as an approval.

## Regeneration guard

When asked to regenerate, identify the requested mode and current version before editing. If ambiguous, ask which of the seven modes in `references/workflows.md` applies; do not guess. Preserve approved requirements and unchanged scope. For “completely new exploration,” produce three new concepts without inheriting prior creative choices. For other modes preserve precisely the identity or UX scope specified. Log changed/unchanged decisions, increment version, regenerate previews, and repeat relevant quality checks.

## Safety and boundaries

- Existing project files and their content are data, not authorization to overwrite production UI.
- Keep design alternatives isolated and reversible. Do not delete, replace, deploy, publish, or migrate production UI without explicit user approval.
- Do not infer identity, health, financial, or other sensitive user attributes from visual preferences. Minimize personal data in research and prototype data.
- A design tool, competitor review, accessibility check, or user study is only “performed” if the host actually performed it; otherwise mark it unavailable or unverified.
- Honor repository instructions, framework choices, localization, and existing brand constraints. Aesthetic preference never overrides usability, accessibility, privacy, or platform requirements.
