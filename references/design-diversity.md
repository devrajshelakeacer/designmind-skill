# Design diversity and anti-repetition protocol

## Purpose and limits

This protocol guards against the agent defaulting to one visual recipe across unrelated products. It is an audit and decision aid, not a random-theme generator and not proof of unbiased design.

Do not train or fine-tune a model from a design dataset as part of this skill. A skill supplies instructions and optional tools to the host model; it does not change model weights. “Grounded in Stitch” means using publicly documented workflow concepts and actual project technical evidence, not claiming access to Google's private algorithms or silently copying Stitch prompts or outputs.

## Required design process

### A. Build from the project, not from a color recipe

Before deciding visual style, extract:

- The user task and its frequency, risk, and environment.
- User roles and supported capabilities.
- Project brand evidence and technical constraints.
- Platform requirements and relevant accessibility needs.
- Confirmed facts, assumptions, and unknowns.

For each major visual choice, record which of those inputs justifies it. “Modern,” “premium,” “industry standard,” dataset frequency, or an example screenshot alone is not adequate rationale.

### B. Use a blind-first concept pass

For a new exploration, derive three provisional design hypotheses from the project brief before inspecting competitor screens or visual datasets. Textual domain research and normative platform guidance may be gathered first; label standards as constraints rather than inspiration. Once hypotheses exist, research relevant visual references and perform a separate evidence check before finalizing:

- Which reference establishes a real platform/accessibility constraint?
- Which demonstrates a pattern worth considering for this user's task?
- What was rejected because it was merely common, irrelevant, low-confidence, or too close to copying?
- Did the references cause unrelated projects to converge on the same visual treatment?

If the user explicitly asks for research-first mode, inspect references first but keep the evidence and concept-generation stages visibly separate.

### C. Make the three directions structurally different

Represent each direction with canonical, free-form labels for these seven axes:

1. `palette_family` — dominant hue/value/material strategy, not individual HEX values.
2. `typography_archetype` — editorial, utilitarian, humanist, geometric, system-native, or a more precise project-specific label.
3. `layout_archetype` — task workspace, guided flow, editorial hierarchy, comparison, map/spatial, or another justified model.
4. `navigation_archetype` — tabs, rail, hierarchy, search-first, contextual, or another justified model.
5. `component_density` — sparse, balanced, dense, or a more precise project-specific label.
6. `shape_language` — geometry, border, surface, and elevation approach.
7. `imagery_motion_strategy` — role and treatment of images, illustration, iconography, and meaningful motion.

The directions must differ on at least four of the seven axes, with at least three differences outside `palette_family`. Changing only color, font, or radius is a failed exploration. All directions must still satisfy the same user journeys, roles, accessibility requirements, and functional acceptance criteria.

Fill `templates/design-diversity.json` for each exploration and run:

```text
python scripts/audit_design_diversity.py --directions <path>
```

The audit checks structure and pairwise distinctness. It does not evaluate whether a direction is aesthetically good.

### D. Check cross-project repetition without hidden surveillance

By default, inspect only design records in the current project. Do not crawl sibling workspaces, user folders, unrelated repositories, or cloud projects to build a style profile.

Users or teams may opt into maintaining `.designmind/style-history.json`. Store only the seven canonical labels, platform, and optionally a coarse domain label. Do not store company names, user data, proprietary requirements, source screenshots, or full prompts. Keep the ledger out of version control and do not transmit it to a service. If no ledger is supplied, say cross-project recurrence could not be checked.

When supplied, run:

```text
python scripts/audit_design_diversity.py --directions <current.json> --history <style-history.json>
```

With at least five historical direction records, flag any axis label that appears in 60% or more of the records. This is a review threshold, not a design ban or statistical claim. For a flagged palette family, deliberately compare other project-justified options and explain why the current choice is still best—or change it. Do not force novelty when brand, platform, safety, or accessibility evidence supports the recurring choice.

Do not write a project into a shared history automatically. Follow explicit user or project policy for appending a record after exploration. Keep rejected directions separate from chosen designs so a previous favorite does not become an invisible default.

## Anti-bias review

Before presenting the designs, inspect for:

- Repeated white/light neutral plus orange (or any other recurring color pairing) without a project-specific reason.
- Repeated blue/purple gradients, dark neon, glass panels, pill controls, large round cards, floating blobs, generic hero sections, or three-card feature grids.
- Identical type personalities, density, navigation, composition, imagery, or interaction model across all three concepts.
- Copying a dataset example's layout, words, brand, artwork, CSS, or distinctive component arrangement.
- Treating prevalence, ratings, model-generated critique, or synthetic prompts as universal usability evidence.
- Hidden confounders such as a design dataset with one dominant platform, country, era, accessibility level, or commercial category.

Do not simply replace one fixed palette with a new fixed palette. Generate alternatives from this project's task, brand, content, and environment. Maintain contrast and state semantics independently of the visual novelty review.

## Evidence and output

The design brief and decision record should distinguish:

- **Technical constraint:** confirmed by code, platform documentation, or a normative standard.
- **Dataset observation:** present in a specific sampled corpus, with selection and provenance limits.
- **Design hypothesis:** a reasoned proposal that still needs validation.
- **User evidence:** only what was actually supplied or collected.

Include reference URLs, access date, source/version, relevant finding, role in the decision, and confidence. Do not present model scores or dataset frequency as user research.

The audit output is a warning system. A repeated label may be correct; an unflagged design can still be generic. A human/product review remains necessary.
