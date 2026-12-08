# Requirements

The Markdown story may live in **any project Git repository** alongside its diagrams, plots, citations, evidence and LaTeX. AI and the human author jointly review and improve the source Markdown before slide creation. Slides must be derived without inventing evidence or silently editing source materials.

Separate the processes: Markdown source review → editable, source-grounded slide proposal → PowerPoint rendering → human ONLYOFFICE review.

The tool must preserve links to source evidence and use original local image assets; source GitHub/commit metadata is recorded when available. The reusable slide skill governs composition; company, thesis and lab profiles change styling/background only.

Implemented acceptance: Markdown can be read from a separate checkout, local images resolve relative to the source, reference links are extracted, a JSON plan is generated with source hash and optional GitHub origin, the plan can be adjusted by a reviewer, validated and rendered to PPTX without altering Markdown.

Not implemented: automated AI Markdown editing, native math, theme application, SVG and visual QA.
