# ADR 0003: Project-owned Markdown and a separate reviewable slide plan

Status: Accepted for baseline implementation.

## Context

The presentation narrative and its experimental evidence belong in each corresponding project repository, where original author and AI can review and revise it. PowerPoint production is a distinct downstream operation.

## Decision

Separate Markdown source work, slide planning and PPTX rendering. The plan command creates independent JSON capturing source file SHA-256, optional GitHub origin/commit permalink, source heading and line number, original referenced images/math/evidence, and editable title/body. Rendering from the plan validates provenance and produces editable PPTX without mutating Markdown.

## Why

This avoids maintaining a copy of the canonical research story inside the presentation-tool repository. Source and slide reviews proceed independently. Immutable commit links plus local source hashes improve reproducibility.

## Trade-offs and limits

GitHub commit metadata is optional and does not represent uncommitted changes. Reviewers must approve condensed slide prose; tool validates assets/equations/references but cannot prove semantic fidelity of rewritten prose. Only local relative PNG/JPG images are supported; remote image downloading is excluded. AI text generation and advanced layout remain planned.
