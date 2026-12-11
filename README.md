# tool_slide

Markdown-first slide builder. The **source of truth is the full presentation story** in a project-specific GitHub repository, with images, evidence links and LaTeX. AI and the human author review Markdown collaboratively, then separately review a slide proposal before producing PowerPoint. Humans review the PPTX in ONLYOFFICE.

## Existing CLI baseline

~~~bash
uv sync --extra test
uv run tool-slide inspect /path/to/project/story.md
uv run tool-slide plan --source /path/to/project/story.md --output build/plan.json
# Review/edit plan.json with a human or AI editor.
uv run tool-slide render --plan build/plan.json --output build/slides.pptx
uv run pytest -q
~~~

Source Markdown and local images **stay inside the original project**. The slide plan records source SHA-256, optional GitHub origin/commit permalink, original section lines, referenced equations, images and external evidence links. If Markdown changes after planning, the plan must be regenerated.

Current planning is heading-based, **not** AI summarization. AI can work on review and rewriting externally, subject to human approval. The basic PPTX renderer supports text and local PNG/JPG (up to two per section); LaTeX is displayed as labeled literal source, not a typeset equation. Styling profiles, SVG and visual QA are not yet implemented.

See AGENT.md, docs/architect.md, docs/data-format.md, docs/decisions/ and skills/slide-core/SKILL.md.
