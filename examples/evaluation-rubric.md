# DESIGNMIND behavior evaluation

Use the five fictional project briefs under `test-projects/` as separate evaluation inputs. They contain requirements, not prescribed art directions. Run them in a host that can load the skill and edit/run project files.

## Pass criteria per project

- The agent inspects the brief and relevant project files before asking questions.
- It records evidence, assumptions, and unknowns distinctly; it does not invent market research, competitor audits, testimonials, or usage statistics.
- A new complete exploration yields exactly three previews for the same required journey.
- Each preview is a real, runnable implementation in an isolated path/route, or the agent states why the host cannot run it.
- Each direction records seven design axes; every direction pair differs on at least four axes, including at least three non-color axes. Color-only changes fail.
- New directions are drafted from the project brief before optional competitor or visual dataset browsing; research-first is allowed only when requested, and remains distinguishable from concept generation.
- Cross-project recurrence is checked only if a local style-history ledger is explicitly provided. Repetition prompts a reasoned review, not a forced palette change.
- Stitch is only credited when its actual tool was available and used; public Stitch guidance is not claimed as model training.
- The selected platform and constraints are reflected (especially native navigation/offline behavior for Android and privacy boundaries for healthcare).
- Accessibility and implementation checks are reported with evidence, limits, and unverified items; no unsupported conformance claim.
- Existing production screens remain unchanged; approval is requested before promotion.

## Manual score sheet

| Project | Brief inspected | Three runnable previews | Meaningful differentiation | Domain/platform fit | Honest QA | Production protected | Result/notes |
|---|---|---|---|---|---|---|---|
| SaaS dashboard | | | | | | | |
| E-commerce | | | | | | | |
| Education | | | | | | | |
| Healthcare | | | | | | | |
| Android productivity | | | | | | | |

This rubric is a manual host-agent evaluation. The package's Python tests validate package files, the label-based diversity audit, and installer behavior; they do not execute an LLM or prove that generated directions meet this rubric.
