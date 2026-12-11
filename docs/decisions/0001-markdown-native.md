# ADR 0001: Markdown is the only content source

Status: Accepted.

## Decision

Use one full Markdown narrative, with relative assets and LaTeX, as the content source. The PowerPoint is a derived reviewable artifact. No Office Word input adapter is included.

## Why

AI can reason about, version, diff and revise Markdown natively. An explicit image/math source makes story-to-slide provenance tractable. The speaker's story remains intact as the slide content is condensed.

## Consequences

Image/LaTeX rendering and source provenance require dedicated code. Existing simplistic heading-based rendering is only a temporary baseline.
