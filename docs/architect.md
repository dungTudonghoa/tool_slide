# Architecture

```mermaid
flowchart LR
  A[ONLYOFFICE DOCX] --> B[DOCX field reader]
  C[Existing PPTX template] --> D[Placeholder validator]
  B --> D
  D --> E[Run-level text filler]
  E --> F[New editable PPTX]
  F --> G[Human visual review in ONLYOFFICE]
```

The original presentation is never overwritten. No AI guessing, remote services or GUI automation are required. Code in `src/` is the ground truth.
