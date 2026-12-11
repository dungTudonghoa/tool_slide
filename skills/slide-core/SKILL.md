---
name: slide-core
description: Apply universal, story-led presentation design standards to slides derived from approved Markdown narratives. Use when planning, writing, reviewing, or rendering presentations for companies, theses, labs, conferences, or teaching; enforce concise, legible, audience-focused slides independently of theme profiles.
---

# Reusable universal slide skill

## Scope and workflow

The Markdown narrative belongs to the source project's repository with references, experimental images and equations. **Two independent reviews:** first AI and author collaboratively review and edit Markdown in source project; then AI proposes concise PowerPoint-oriented slide content in a separate plan for human review. ONLYOFFICE is used for final visual review.

## Markdown collaboration

1. Read source repository contributor rules before proposing edits.
2. Review coherence, math, citations and figures with human author.
3. Suggest source edits as explicit diff/PR; never silently overwrite canonical Markdown.
4. Keep image assets and experimental evidence in source repository.
5. Preserve external evidence links and map slide claims to source.
6. Record source hash and, when possible, immutable GitHub commit permalink.
7. Re-review and regenerate slide plan after canonical source changes.

## Slide proposal rules

1. Preserve story, equations, evidence, results and citations.
2. Condense paragraphs to slide-language, not verbatim prose, without inventing claims.
3. Aim for one takeaway per slide with meaningful titles.
4. Use original images and math from approved Markdown.
5. Separate plan approval from rendering; human may reject or revise proposed copy.
6. Record source lines, references and assets in plan.
7. Prefer clear hierarchy, whitespace, contrast and legibility.
8. Split dense content; do not silently omit crucial evidence.
9. Flag missing assets, math renderer limits and overflow.
10. Human reviews final PPTX in ONLYOFFICE.

## Story-first presentation philosophy

A presentation has three different parts: **the story**, **the slides**, and **the live telling**. Slides support the speaker and the audience; they are not a transcript or a teleprompter. Never optimize a deck to be read aloud word-for-word. The complete approved Markdown remains the canonical story and provenance record; visible slide copy is an intentionally selective layer.

## Universal visual and editorial rules

1. **One point per slide.** Write a takeaway-style title that answers "Why is this slide here?" Two tightly related points are acceptable only when the reveal order is clear. Prefer a separate slide/build for each step.
2. **Only show what will be discussed.** Keep on-slide text as short headlines, keywords or labels rather than sentences or paragraphs. Remove ornamental facts and unused details; retain crucial source evidence and technical precision in the approved narrative, slide plan, speaker notes (when supported), or optional backup slides. Never silently discard or invent substantive claims.
3. **Big, simple typography.** Use sans-serif fonts (Arial, Helvetica, Calibri, or equivalent). Aim for roughly 20–36 pt on projected content, larger for a brief headline; ensure diagrams, axes and labels are legible from the back of the room. Adapt to viewing distance rather than shrinking text to fit.
4. **High contrast and whitespace.** Prefer dark text on a light background or light text on a dark background. Allocate generous empty space; avoid slide-filling text, plots and formulas. A single image, one short phrase, or an intentional blank slide is valid.
5. **Few or no bullets.** Avoid bullet lists by default, especially a list with one bullet. If a list is essential, keep it short and reveal each item after explaining the prior one. Do not rely on transitions or complex animation for decoration.
6. **Strong visuals.** Prefer relevant, high-resolution figures and readable diagrams to prose. Remove journal-style figure/table/equation numbering from visible slides unless needed for cross-reference. If the story genuinely needs movement, consider a short video or GIF, but use a still/storyboard fallback where playback is unavailable.
7. **Respect attention.** Put organization logo and date on the opening slide only by default. Avoid repeating nonessential footer chrome. Avoid ALL-CAPS headlines and gimmicky slide transitions.
8. **Time is for the narrative.** Do not impose a fixed slide count per minute. Use as many concise slides as the actual rehearsal permits. Explain the problem, approach and takeaway rather than compressing every technical detail into the main talk.
9. **Progressive disclosure with honest fallbacks.** Reveal items/images stepwise only when this helps the speaker explain them. Until animation/build support exists, propose sequential slides or explicit plan stages; do not claim the current PPTX renderer supports reveals, video embedding or speaker notes.
10. **Software-agnostic judgment.** A good composition does not depend on Keynote, PowerPoint, or LaTeX. This repository outputs editable PPTX for ONLYOFFICE review; the author's software preference does not change these design principles.

For editorial examples, exceptions, and a human review checklist, consult [references/presentation-style.md](references/presentation-style.md). These principles are **design targets** for planning and review, not implemented automatic enforcement in the baseline renderer.

## Style separation

This skill governs universal content and composition quality. Context-specific styles under styles/*.yaml change mainly background, branding, typography and palette, not source facts or formulas.

## Implementation boundary

Current CLI 'plan' generates a deterministic heading-based **draft JSON** with provenance; it does not call AI or rewrite narrative automatically. Human or an external AI may propose condensed slide text within plan. 'render --plan' creates basic PPTX; style profiles, native math and visual QA remain planned.
