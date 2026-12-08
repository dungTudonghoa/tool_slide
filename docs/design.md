# Design

## Responsibilities

**Source author and AI reviewer:** work directly in Markdown-owning project repository. AI proposes improvements to narrative, citations and structure; human reviews before changes become source truth.

**Slide planning:** an independently saved JSON plan records source filename, SHA-256, optional GitHub repository/commit permalink and slide drafts. Each slide has source_line, source_heading, editable title/body, local image paths, source LaTeX expressions and evidence URLs. Editing plan title/body does not edit Markdown.

**Rendering:** open reviewed plan, confirm source SHA-256, validate image/math/evidence references against source section, then create PPTX. Renderer is deterministic and basic; no automated semantic AI judgement, theme application or visual QA.

## Source repository assets

Local PNG/JPEG images resolve against Markdown directory in checkout. Remote image URLs are rejected rather than downloaded implicitly. Source project can keep images in its own repository using relative links. HTTP evidence links remain in plan JSON. Last Git commit permalink does not represent local uncommitted edits.

## Style layering

The universal skill governs clarity and layout principles, while styles/*.yaml hold background, fonts, colors and footer only. Profiles must not alter facts, equations or evidence. Profile application is planned.

## Known limits

Basic renderer inserts text, up to two source images per section, and literal LaTeX rather than typeset Office equations. It does not check overflow. Planner defaults to one slide per Markdown heading; AI-guided segmentation remains future work.
