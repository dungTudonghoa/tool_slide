# Architecture

## Product target versus existing implementation

Markdown story, relative media assets and LaTeX are the **only content sources**. The future AI planner condenses narrative into slide language; a reusable universal skill governs slide craft; visual profiles change background, theme and branding only; renderer exports PPTX for human approval in ONLYOFFICE.

```mermaid
flowchart TD
  A[story.md + assets + LaTeX] --> B[Markdown parser]
  B --> C[AI narrative-to-slide plan - planned]
  D[Universal slide skill] --> C
  C --> E[Plan with source provenance - planned]
  E --> F[PPTX renderer]
  G[Contextual visual profile] --> F
  F --> H[Editable slides.pptx]
  H --> I[Visual QA - planned]
  I --> J[Human ONLYOFFICE review]
```

**Implemented today:** basic Markdown heading segmentation, paragraph extraction, local PNG/JPG image insertion, literal LaTeX preservation, editable PPTX export. **Not implemented:** AI slide condensation, native equations, SVG, style application, overflow analysis and visual QA. Keep these boundaries explicit. No Office-document content input is supported.
