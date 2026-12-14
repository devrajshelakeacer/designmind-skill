# Design decision engine

Use this sequence for each direction. Do not treat the example adjectives as presets.

## 1. Product and experience thesis

Extract evidence for product purpose, user roles, task frequency/risk, business model, brand, domain conventions, and competitive position. State:

- What the product enables and its primary user job.
- What the interface must make obvious, safe, and trustworthy.
- Intended emotional tone and a reason grounded in audience/context.
- One differentiation opportunity and one constraint.

Do not present unsupported audience psychology as research.

## 2. Divergent direction hypotheses

Develop three independent hypotheses. Each must propose a different interaction/composition strategy, not just a theme. Before visual inspiration research, write these hypotheses from the project brief (unless the user explicitly requests research-first), then use references as a separate evidence check. See `references/design-diversity.md`.

Record each direction against seven axes: palette family, typography archetype, layout archetype, navigation archetype, component density, shape language, and imagery/motion strategy. Across every direction pair require at least four different axes, including three non-color axes. Use free-form labels grounded in the product; they are comparison fields, not a menu of approved styles. The local checker is `scripts/audit_design_diversity.py`.

Examples of axes to consider—not templates—include task-first workspace vs. guided workflow, editorial discovery vs. dense operational control, or spatial browsing vs. structured comparison. Choose axes from the actual product.

Check that each direction can support the same required tasks, roles, states, and accessibility needs. Reject and rethink concepts that only differ by hue or card radius.

## 3. Visual identity and system

For each direction, decide and explain:

- **Color:** named HEX tokens for brand, accent, page/surface, text, border, focus, and semantic feedback; include light/dark behavior if required. Test text and meaningful non-text contrast. Avoid relying on color alone.
- **Type:** heading/body/optional accent families, fallback stack, weights, fluid scale, line lengths and line height. Prefer available/local or system fonts unless webfont licensing, subset, loading and language coverage are understood.
- **Layout:** content-first hierarchy, navigation model, grid/container, density, spacing scale, responsive changes and page relationships.
- **Components:** shape/radius, inputs, actions, tables/lists, cards only when they clarify grouping, elevation, icon treatment, and hover/focus/pressed/disabled/error/loading states.
- **Media and motion:** art direction and source/rights status; motion only when it communicates state or causality. Respect reduced-motion preferences and avoid layout/performance regressions.

Do not add colors or component patterns merely because they appear in a popular design system.

## 4. Anti-generic review

Ask of each element: What user task or product identity does it serve? Could the same treatment be dropped into an unrelated app unchanged? If so, make it specific or remove it.

Explicitly inspect for unsupported stats/testimonials, default purple/blue gradients, gratuitous glass, floating blobs, repeated three-card sections, excessive pills/rounded cards, unmotivated whitespace, randomly paired fonts, decorative motion, and dashboard-template reuse. These are review prompts, not categorical bans: retain only when rationale and evidence support them.

## 5. Decision record

Record a concise rationale and confidence for each major choice, with evidence links or local paths. Mark unknowns and trade-offs. Keep tokens scoped per direction until a user chooses. Do not merge systems before approval.

If a user supplies `.designmind/style-history.json`, review recurring labels without treating frequency as proof that a style is wrong. Never inspect unrelated projects or auto-share records. Record when no historical comparison was available. A justified brand/platform/accessibility choice may repeat.
