# Workflows

## Project intelligence and exploration

Inspect project instructions and targeted product docs/code before designing. Look for README, requirements, route/screen structure, framework/dependencies, existing design files/tokens, brand assets, roles, and journeys. Avoid reading secrets, unrelated generated/vendor content, or huge trees without need. Summarize findings in `design-brief.md` and distinguish evidence from assumptions.

For a new exploration, use the blind-first concept pass and seven-axis diversity check in `references/design-diversity.md`. Only after recording three independent hypotheses, consult competitor screens or visual datasets as a separate evidence check; normative platform and accessibility references may be consulted earlier as implementation constraints. User-requested research-first mode is allowed, but keep research and concept generation distinct. Stitch guidance and integration behavior are in `references/stitch-method.md`; the integration is optional.

Select representative screens from the primary journey, not a checklist of every possible page. Include relevant loading, empty, error, validation, permission, and success states. For a dashboard, make hierarchy follow user actions rather than filling the canvas with generic charts. For commerce, consider product finding, details, cart and checkout only when requirements include them.

Create `templates/design-diversity.json` with one record per proposed direction, using product-specific labels for palette family, typography archetype, layout archetype, navigation archetype, component density, shape language, and imagery/motion strategy. Every pair must differ on at least four axes and at least three non-color axes. Run `python scripts/audit_design_diversity.py --directions <file>` when Python is available. If it cannot run, apply the same comparisons manually and clearly report that the script was not run. The script audits labels, not rendered design quality.

Check cross-project recurrence only if the user/team explicitly provides its local `.designmind/style-history.json`. Never scan unrelated directories, repositories, or remote projects to create history. With five or more prior direction records, the checker warns if an axis label appears in at least 60% of them. Treat this as a prompt to reconsider and explain—not as a ban. Do not append history automatically or send it to external tools.

Create a separate preview for each direction using the project's language/framework and build conventions. Keep existing production entry points untouched. If a genuine preview cannot be run, provide the real source files and explain how to launch them; do not label a textual mockup a working preview.

## Website

Design connected responsive pages for the real scope. Demonstrate navigation and the primary conversion/task flow. At narrow widths, deliberately reorganize content and controls; do not merely scale desktop. Include semantic headings/forms, visible focus, error messaging, and keyboard-operable controls.

## Android

Use native app architecture and Compose/Views already in the project. Map destinations and back behavior; consider system bars/insets, touch targets, keyboard/IME, permissions, dialogs/bottom sheets, process/lifecycle behavior, offline/error/loading/empty states, and accessibility semantics. Apply current Android/Material guidance when suitable, not as a substitute for project-specific needs. Do not build a website squeezed onto a phone.

## iOS

Use SwiftUI/UIKit conventions present in the project. Consider navigation stacks/tabs, safe areas, system controls, Dynamic Type, VoiceOver, keyboard, permissions, sheets, empty/error/loading states, and platform behavior. Check current Apple HIG when available. Do not present web layouts inside a phone frame as native screens.

## Existing interface audit

Audit the requested scope without restyling by default. Capture current behavior and user tasks; prioritize findings by impact and evidence. Separate directly observed issues from heuristic concerns. Include keyboard/focus, contrast, responsive layouts, navigation, hierarchy, state coverage, consistency, and technical constraints. Create `design-audit.md`; propose targeted changes and ask before broad visual replacement.

## Regeneration modes

Before any modifications, state the current version and confirm the applicable mode:

1. **Completely new exploration:** create three fresh directions. Preserve requirements, discard prior creative identity as input.
2. **Same direction, new variations:** retain chosen identity and produce three distinct compositions/treatments.
3. **Improve one direction:** retain its core identity and fix named or audited weaknesses.
4. **Combine directions:** merge only explicitly chosen strengths into one coherent system; resolve conflicts deliberately.
5. **Change visual identity:** change visual language while retaining approved functionality and information architecture.
6. **UX-only improvement:** preserve visual identity; change specified IA, flows, accessibility, and interactions.
7. **Custom change:** constrain work to the named page/screen/component/property unless user expands scope.

If mode/scope is not clear, ask before regenerating. Log what changed, what stayed, source version, new version, and check results. Rebuild previews and repeat affected QA.

## Continue and approval

On continuation, read the current brief, selected `DESIGN.md`, decision/version logs, and audit. Do not reopen exploration when an approved design exists unless asked. If no approved direction exists, present current alternatives and ask for a decision. A request to review is not approval to implement.

After approval, update the selected system and approval record, then implement only the agreed production scope. Keep design records and existing unrelated project changes. Record the approved version, approver input (without unnecessary personal details), and date.
