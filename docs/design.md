# Design

## Semantic content

`story.md` owns the narrative, figures, formulas and citations. A future AI planner shortens slide copy while preserving argument and provenance. It must not add or change source facts. Headings are narrative sections; they should not necessarily force slide boundaries once the planner is implemented.

## Two independent style layers

`skills/slide-core/SKILL.md` gives universal slide writing, legibility, information density and visual quality rules. `styles/*.yaml` only adjust company/thesis/lab visual appearance, mainly background, typography, colors and branding. A profile must not change mathematics, evidence or conclusions.

## Rendering

Images come from relative Markdown references. LaTeX remains authoritative source; native equation rendering is planned, and the current output explicitly labels its literal LaTeX fallback. The baseline generates simple PPTX slides without styling. Full layout and QA will come later.
