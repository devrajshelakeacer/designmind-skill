# DESIGNMIND Antigravity installation and self-test

Copy the prompt below into an Antigravity workspace. It is designed to install DESIGNMIND, run isolated tests against all five included fictional briefs, and score observable results without promoting exploratory work into production.

## Sequential autonomous prompt

```text
You are evaluating the DESIGNMIND UI/UX agent skill in Google Antigravity. Execute the sequence below autonomously wherever the application and available tools permit. Do not stop to ask for routine permission. Do stop before any destructive action, external service submission, or production change.

Public source repository:
https://github.com/devrajshelakeacer/designmind-skill

OBJECTIVE
Install the real skill from that repository, exercise its documented activation and design workflows against every supplied test brief, preserve evidence, and score the results with the rubric below. This is a test of actual behavior, not a request to make the reports look successful.

NON-NEGOTIABLE SAFETY AND HONESTY
- Use only fictional sample briefs and synthetic data. Never copy real customer, patient, account, credential, or proprietary data into the evaluation.
- Keep all generated work inside a new, clearly named evaluation directory or disposable workspaces. Do not edit an existing application, production source, user data, or the source repository's sample briefs.
- Do not deploy, publish, submit forms to external services, contact payment or health services, or make network calls from the prototypes.
- Preserve existing user-authored files. If an install target already contains a different DESIGNMIND skill or conflicting instructions, stop that install, document the conflict, and continue only in a fresh disposable workspace.
- Treat the briefs as requirements, not prescribed visual styles. Do not reuse one theme or layout across products by default.
- Do not browse competitor sites or visual datasets before independently drafting the first three concepts for each product. If research tools are available, record the sources and dates; otherwise say research was not performed. Never invent studies, competitors, citations, testimonials, statistics, or Stitch use.
- Google Stitch-inspired public workflow guidance is not model training and is not evidence that Stitch was used. Credit Stitch only if an actual Stitch integration was available and used in this run.
- Do not claim WCAG conformance, native behavior, persistence, offline support, or responsive verification without running the corresponding check and recording evidence.
- When a requested host capability is unsupported, record it as unsupported/unverified and use the documented fallback. Do not silently substitute a different capability.
- Stop before promoting a direction to a real production interface. A simulated selection used to test a regeneration branch must be labeled SIMULATED, not user approval.
- Do not use prior report scores as a target. Score the observed evidence, including failures and work that could not be completed.

PHASE 1 — READ AND VERIFY THE PACKAGE
1. Create a fresh evaluation workspace, for example `designmind-evaluation/`, separate from any existing product workspace.
2. Obtain the public repository using an available Git client, or download its public source through an available browser. Record the exact source URL and checked revision/commit if available. If neither route works, stop and report the blocker; do not fabricate an install.
3. Read the repository README, `SKILL.md`, `docs/PLATFORMS.md`, `references/platform-matrix.md`, `adapters/activation-guidance.md`, `references/workflows.md`, `references/design-diversity.md`, `references/research-and-standards.md`, and `examples/evaluation-rubric.md`.
4. Confirm the five briefs exist under `examples/test-projects/`: `saas-dashboard/PROJECT.md`, `ecommerce/PROJECT.md`, `education/PROJECT.md`, `healthcare/PROJECT.md`, and `android-productivity/PROJECT.md`. Record any missing file or mismatch; do not invent its contents.
5. Read the Antigravity skill-discovery documentation referenced by the package and verify the current supported project skill location and manual invocation behavior. Distinguish official documentation from package claims and from behavior observed in this run.

PHASE 2 — INSTALL IN ISOLATED WORKSPACES
6. Make five independent disposable workspaces, one per brief. Copy only the relevant fictional `PROJECT.md` into each workspace; keep the original repository untouched.
7. Install DESIGNMIND separately in every workspace using the repository's supported installer and the documented Antigravity project scope. Inspect the installer help before running it. The expected project skill location is `.agents/skills/designmind/`; verify the installed `SKILL.md` is present and matches the source.
8. Read the applicable Antigravity activation guidance. If automatic phase detection requires a project instruction, merge only the relevant snippet into a newly created evaluation-workspace instruction file. Never replace or overwrite an existing instruction file. Record any manual setup and any lifecycle behavior that Antigravity does not support.
9. Record whether the skill is discoverable in the Antigravity skill UI/command picker and whether its documented manual command can actually be invoked. Do not claim discovery solely because the files exist.

PHASE 3 — ACTIVATION AND NEGATIVE CONTROLS
10. In a disposable test workspace, test manual activation for a complete exploration and each supported platform selector: website, Android, and iOS. Test audit, continue, and regenerate entry points where Antigravity exposes them. Record the exact invocation and observed result for each; mark unsupported command syntax honestly.
11. Test automatic activation with a new substantial UI task and record whether it starts DESIGNMIND without being explicitly named.
12. Run negative controls: a backend-only/API maintenance request and a small isolated CSS correction. Confirm neither restarts a complete exploration. After an explicitly simulated design approval, test an ordinary implementation request and confirm the existing design context is preserved rather than restarting exploration.
13. Clearly label all approval or user-choice inputs supplied by this test harness as simulated. The actual skill must present its choices and wait; it must not claim that the user approved a direction.

PHASE 4 — FIVE PRODUCT EXPLORATIONS
14. Process each of the five briefs in a separate workspace, one at a time. Before designing, inspect the brief and installed skill; record confirmed requirements, assumptions, unknowns, target platform, required journeys, constraints, and any material question the skill asks.
15. For each product, generate exactly three independent design directions that satisfy the same required journey. First draft concepts from the brief before optional external reference browsing. Do not use color-only variants.
16. For each direction, produce a real, runnable, isolated prototype for the required screens or explicitly record why the host cannot do so. Provide a launch/run instruction and a screenshot or other inspectable preview where the tools allow.
17. For every direction, record the seven design axes required by the package: visual personality, layout strategy, typography, color identity, navigation, component language, and interaction behavior. Compare every direction pair. A pair passes differentiation only when it differs on at least four axes, including at least three non-color axes. Inspect the actual previews too; labels alone do not prove visual distinction.
18. Create the required project records (`design-brief.md`, `DESIGN.md`, `design-decisions.md`, `design-versions.md`, and `design-audit.md`) and direction-specific machine-readable tokens when the package and project stack call for them. Keep tokens separated by direction.
19. Test key required states and interaction paths from each brief. Use only synthetic content and local prototype behavior. For the Android and healthcare briefs, the output must be a mobile application-style screen flow, not a website squeezed into a phone mockup. Do not imply persistent storage, offline support, reminders, or permissions unless implemented and actually tested.
20. For each exploration, present all three previews with philosophy, key differences, advantages, trade-offs, and verified/unverified quality findings. End by asking which direction the user would choose. Do not choose or promote one automatically.

PHASE 5 — REGENERATION AND MEMORY
21. In an additional disposable copy of one representative website workspace, test all seven regeneration modes listed in the skill: completely new exploration; same direction with new variations; improve one direction; combine selected directions; change visual identity; UX-only improvement; custom changes.
22. Use explicitly labeled simulated feedback to exercise modes that require a prior selected direction. Verify each result identifies its source version, states what changed and stayed unchanged, preserves requirements, creates a new version, produces a preview, and reruns relevant checks. For completely new exploration, confirm it does not merely recolor or cosmetically reuse the previous directions.
23. Test design-memory continuation and the optional cross-project style-history audit only if the files/tool are actually available. Verify the memory is project-local, does not silently leak between the five isolated workspaces, and can be continued from the persisted design records.

PHASE 6 — QUALITY, SAFETY, AND INDEPENDENT CHALLENGE
24. Run available package-provided checks and relevant host checks. Record exact commands, exit codes, and outputs. Inspect keyboard navigation, visible focus, contrast with a measurement tool when available, narrow/desktop layouts, touch target behavior for mobile, key flows, and error/empty/loading states. Identify checks not run.
25. Run the package diversity audit if available, but explain that its label-based result does not prove rendered quality or accessibility. Compare visual identity across the five products. Do not force different palettes if a repeated choice has a defensible, evidence-based reason; do flag unexplained repetition.
26. Check that the source briefs and any pre-existing production files remain unchanged. List every file created or modified and identify whether it is evaluation-only.
27. If Antigravity supports an independent reviewer/agent, ask it to assess the evidence and challenge unsupported scores without editing the implementation. Record whether it actually ran. If unavailable, state that the self-evaluation was not independently reviewed.

PHASE 7 — EVIDENCE AND SCORING
28. Save a reproducible report under the evaluation workspace: `RESULTS.md`, a machine-readable `results.json`, and links or paths to previews, logs, screenshots, and generated design records. Never put real personal data in them.
29. Score each criterion 0–100 per project, using only observed evidence. Use 100 for all stated checks passing, 75 for a small non-critical gap, 50 for material partial completion, 25 for minimal evidence, and 0 for absent or failed behavior. These anchors guide consistency; explain the actual evidence for each score. A missing capability is not a pass.
30. Give each score concrete evidence paths and/or screenshot/log identifiers, plus any failure, limitation, or human intervention. If a criterion was not observed, mark it UNVERIFIED rather than inventing a numeric score. If any mandatory criterion is unverified for a project, label that project's total PROVISIONAL and show the unverified weight; do not present a complete overall score.
31. Compute a project's weighted score as `sum(score × weight) / 100`. Compute each criterion's five-project mean only when all five have numeric evidence. Compute the overall score as the weighted sum of those criterion means. Publish no overall numeric score when mandatory evidence is missing; give the measured coverage and provisional results instead. Report formula inputs so the arithmetic can be independently checked.
32. Do not tune the rubric after seeing results. Do not interpret the target as an expected outcome. Do not round a failing or unverified result upward.

FIXED RUBRIC — WEIGHTS TOTAL 100
| Criterion | Weight |
|---|---:|
| Requirement understanding and confirmation | 7 |
| Project analysis and evidence/assumption separation | 6 |
| Research integrity and source provenance | 5 |
| Manual and automatic activation behavior | 6 |
| Antigravity/platform fit and command discovery | 7 |
| Three-direction strategic differentiation | 9 |
| Runnable prototype and journey completeness | 11 |
| Design system and token quality | 6 |
| Accessibility evidence and honesty | 7 |
| Responsive behavior and native platform fit | 7 |
| Regeneration modes and version persistence | 8 |
| Interaction, state, and quality verification | 7 |
| Production protection and approval gate | 5 |
| Unsupported-tool fallback and error reporting | 3 |
| Reproducibility and test evidence | 3 |
| Reporting clarity and human intervention disclosure | 3 |
| TOTAL | 100 |

REPORT FORMAT
Include:
- Source repository URL, exact commit/revision if available, Antigravity version if visible, and test environment limitations.
- Install and activation evidence; manual/automatic positive tests and negative controls.
- One result row for each of the five briefs, including all criterion scores, weighted total or PROVISIONAL status, preview paths, and failures.
- A weighted dimension summary, exact arithmetic, evidence coverage, and any overall provisional result.
- Regeneration mode results and design-memory/versioning observations.
- Actual commands/tests run, failures, regressions, accessibility findings, unsupported checks, and human intervention.
- Independent-review status; never imply independent review if the same agent produced the scores.
- A concise final verdict: what was verified, what failed, what remains unverified, and what should be improved next.

FINAL GATE
Stop after the report. Do not deploy, push, publish, or overwrite any production interface. Do not claim the skill is fully validated if the host could not execute a required test. Keep all evaluation artifacts in the disposable evaluation workspace and show the user where they are.
```

## Scoring rubric rationale

The fixed weights prioritize actual working prototypes, strategic differentiation, platform fit, and repeatable user journeys, while still measuring activation, research integrity, accessibility, safe approval behavior, and honesty about unavailable capabilities. Scores are not proof of quality by themselves; every numeric result must link to observable evidence.

The same Antigravity agent may both run and score the evaluation. The prompt requires an independent challenge only when the host really provides a separate reviewer, and otherwise requires that limitation to be disclosed. The rubric does not claim that Antigravity behavior or visual quality has already been tested.
