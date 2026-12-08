# tool_slide

**Markdown-first slide builder**: a complete presentation story in Markdown is the source of truth. The system is being designed to turn narrative prose, referenced figures, tables and LaTeX into concise PowerPoint slides. People primarily review the generated `.pptx` in ONLYOFFICE.

## Current executable baseline

The present CLI is a **small deterministic baseline**, not yet the planned AI planner or fully designed renderer:

```bash
uv sync --extra test
uv run tool-slide inspect story.md
uv run tool-slide render --source story.md --output build/story.pptx
uv run pytest -q
```

Use `#` or `##` headings to create draft slides. Paragraphs are inserted as visible text and PNG/JPG images referenced with `![caption](assets/image.png)` are embedded. Display LaTeX enclosed in `$$` is currently preserved as visible source notation with a `LaTeX:` prefix **rather than a professionally typeset Office equation**. The current draft renderer does not apply the style profiles, perform semantic AI condensation, insert SVG, render mathematical notation, or detect visual overflow. These are planned, not claimed working features.

## Intended product workflow

1. Human and AI work on a full `story.md` with source figures and equations.
2. A universal slide skill guides AI to propose concise slide-language text while preserving all facts.
3. A separate style profile changes branding/background for company, master's thesis, or lab presentations.
4. PPTX renderer produces editable slides; visual QA and human ONLYOFFICE review follow.

See `AGENT.md`, `docs/architect.md`, `docs/requirement.md`, `docs/design.md`, and `skills/slide-core/SKILL.md` for planned behavior. The code under `src/` is the ground truth.
