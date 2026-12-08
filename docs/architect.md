# Architecture

Markdown belongs to its **project repository**. AI and the author review and edit that Markdown there, linking to original evidence and image assets. tool_slide is a separate, reusable tool: it consumes a checked-out story and produces an intermediate plan for review before rendering an editable PPTX. No Markdown copying into the tool repository is required.

~~~mermaid
flowchart TD
  R[Project GitHub repository] --> M[story.md and assets and evidence links]
  H[Human author] <--> A[AI Markdown editor and reviewer]
  M <--> A
  M --> P[Markdown parser]
  P --> Q[Slide plan JSON with source commit and references]
  K[Universal slide skill] --> A
  A --> Q
  Q --> U[Human reviews and edits slide plan]
  U --> T[PPTX renderer]
  V[Visual profile: company, thesis or lab] -. planned .-> T
  T --> O[Editable PPTX]
  O --> W[Human ONLYOFFICE review]
~~~

## Clear boundary between source review and slide planning

1. **Markdown review:** the author and AI propose/review changes to original Markdown in the project repository. Changes require human acceptance. Images and evidence remain there.
2. **Slide planning:** tool-slide plan --source /checkout/story.md --output /work/plan.json extracts headings, text, math, source paths and evidence URLs. JSON is a **reviewable draft**, not semantic AI-generated slide copy. AI may separately propose concise wording inside the plan for human acceptance.
3. **PowerPoint output:** tool-slide render --plan /work/plan.json --output /work/deck.pptx. Source hash detects content changes between planning and rendering; referenced source equations, links and images must still exist in corresponding section.

The source.git.permalink uses GitHub repository and commit SHA, when available, not mutable branch URL. File hash also records exact local Markdown bytes. For locally modified or uncommitted source files, GitHub permalink identifies only last committed version; hash is authoritative for local state.

## Implemented versus planned

Implemented: Markdown parser, locally checked-out PNG/JPG assets, link extraction, reviewed JSON plan, source hash, optional GitHub origin and commit metadata, basic editable PPTX from Markdown or plan, literal LaTeX fallback.

Planned: automated AI editorial workflow, semantic slide layout selection/condensation, asset-level provenance, applied style profiles, native Office equations, diagram/SVG support, overflow detection and visual QA. Remote HTTP image fetching is **not** part of baseline.
