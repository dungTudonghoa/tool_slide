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

## Style separation

This skill governs universal content and composition quality. Context-specific styles under styles/*.yaml change mainly background, branding, typography and palette, not source facts or formulas.

## Implementation boundary

Current CLI 'plan' generates a deterministic heading-based **draft JSON** with provenance; it does not call AI or rewrite narrative automatically. Human or an external AI may propose condensed slide text within plan. 'render --plan' creates basic PPTX; style profiles, native math and visual QA remain planned.
