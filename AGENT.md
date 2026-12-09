# AGENT.md — Rules for AI and human contributors

## Purpose
- The product goal is to turn a full Markdown presentation narrative into a concise PowerPoint deck.
- Markdown owns story, facts, images, tables and LaTeX; the PPTX is derived output.
- The implemented baseline parses Markdown into draft PPTX slides without AI planning.

## Mandatory reading order
- Read AGENT.md first.
- Read docs/architect.md second.
- Read src/ third; code is the ground truth.
- Read tests/ fourth.
- Read docs/decisions/ fifth.
- Read docs/api.md sixth.
- Read docs/data-format.md seventh.
- Read docs/use-cases.md eighth.
- Read docs/deployment.md ninth.
- Read conversations/ tenth if additional context is needed.
- Also check docs/requirement.md and docs/design.md.

## Source of truth
- When documentation conflicts with implemented code, trust code.
- Report discrepancies instead of making silent assumptions.
- Tests express expected behavior but may also be outdated.
- Explain any meaningful behavior mismatch.

## Explicit over implicit
- Markdown is the only content source; preserve provenance from narrative to slides.
- Never invent facts, equations, images, citations, or figures absent from the Markdown story.
- Ask the human when required intent is truly ambiguous.
- Do not expand scope without approval.
- AI may propose and review Markdown edits with its author before slide planning.
- Do not invent new requirements.

## Rationale matters
- Explain WHY every architectural decision is taken.
- Describe tradeoffs, not only mechanics.
- Record decisions as Markdown ADRs.
- Explain rejected choices.
- Document known limitations.

## Text-first documentation
- Use Markdown for design and requirements.
- Use Mermaid for architecture diagrams.
- Never use binary formats for documentation.
- Markdown is the single narrative source; PPTX is the derived review artifact.
- Avoid sensitive screenshots or real presentation content in repository.

## Currently implemented behavior (Markdown baseline)
- Read UTF-8 Markdown headings, paragraphs, images, and display LaTeX.
- Detect invalid image paths and unclosed display math.
- Render a basic editable PPTX from Markdown heading sections.
- Preserve LaTeX verbatim as visibly labeled text, not typeset equations.
- Support PNG/JPG; SVG and math rendering are future work.
- Do not claim baseline performs AI slide planning or style rendering.
- Produce a separate editable PPTX.
- Use only local file operations.

## Non-goals
- Markdown story-to-slides and visual QA are not implemented yet.
- Never claim planned behavior is tested or shipping.
- Do not conflate format-independent slide planning with PPTX rendering.
- No internal ONLYOFFICE plugin at this phase.
- No network API, gRPC or protobuf service.
- No reading protected or inaccessible source files without authorization.
- No automatic overflow correction.
- No unrequested semantic changes while applying theme or background profiles.

## Safety
- Never overwrite the input Markdown or source assets.
- Never commit private documents.
- Do not print secrets.
- Do not attempt to bypass source data protection.
- Validate before writing output.
- Fail clearly on unsupported structures.
- Keep editing deterministic.

## Code practices
- Keep functions about 50 lines or fewer.
- Split longer functions by responsibility.
- Comment WHY, not WHAT.
- Use clear function names.
- Use explicit type hints.
- Prefer small dependencies.
- Handle errors with actionable diagnostics.
- Do not suppress exceptions without justification.

## Testing
- Write focused tests for changes.
- Use synthetic Markdown, images and PPTX fixtures.
- Test valid replacement.
- Test missing images and invalid markup.
- Test LaTeX source preservation.
- Test output file generation.
- Test that source Markdown stays unchanged.
- Test content provenance as planning functionality arrives.
- Do not claim visual fidelity from unit tests alone.

## Human AI workflow
- Human authors and AI jointly review Markdown changes in the source repository.
- Human runs and debugs on the actual workstation.
- Human provides error logs and stack traces.
- AI analyzes logs and proposes fixes.
- Human verifies and applies proposed changes.
- Human visually checks generated slide layouts in ONLYOFFICE.
- AI reports what is unverified.
- AI should not claim remote actions it has not performed.

## Architecture
- Implemented: Markdown reader extracts narrative sections and local image refs.
- Implemented: simple PPTX renderer converts sections into basic draft slides.
- Implemented: LaTeX is preserved literally until equation renderer exists.
- Target: Markdown parser extracts structured narrative and media references.
- Target: AI generates source-grounded slide plan and concise slide copy.
- Target: base slide skill governs composition independent of audience.
- Target: profile changes visual styling and backgrounds only.
- Target: renderer creates editable PPTX and visual QA artifacts.
- A project repository checkout may own the Markdown and referenced images.
- A reviewable slide plan separates source review from PPTX rendering.
- Remote HTTP image fetching is unsupported in the baseline.

## Documentation maintenance
- Update README for changed user workflows.
- Update docs/architect.md for new modules.
- Update docs/design.md for layout behavior.
- Update docs/requirement.md for scope.
- Update docs/api.md for interface changes.
- Update docs/data-format.md for Markdown story and planning schema.
- Record design changes in docs/decisions/.
- Keep documentation aligned with actual source.

## Development workflow
- Read files in mandatory order.
- Inspect existing implementation.
- Reproduce reported issues before fixing.
- Write the minimal targeted change.
- Run automated tests.
- Report exact test output.
- Propose changes in a reviewable branch.
- Do not merge without human review.

## Deployment
- Support ordinary local Python environments.
- Do not require root.
- Keep dependencies pinned by future lockfiles when relevant.
- Do not upload document contents to cloud services.
- Use ONLYOFFICE for final PowerPoint visual review.
- Clearly report encrypted or malformed inputs.

## Definition of done
- Implemented baseline: Markdown content appears in a draft PPTX output.
- Original deck is preserved.
- Result remains editable.
- Mapping failures are understandable.
- Source and docs agree.
- Unit tests pass.
- Human visual verification is noted.
- New behavior is within scope.

## Review checklist
- Is feature explicitly requested?
- Is every generated slide claim traceable to the Markdown story?
- Are source files immutable?
- Are errors understandable?
- Is rationale documented?
- Is regression testing present?
- Can human reproduce the workflow?
- Did we avoid hidden behavior?

## Target: Markdown narrative and reuse
- A Markdown document is a complete story, not a manual slide-by-slide form.
- Preserve headings and argumentative flow when planning slides.
- Keep the original narrative unchanged by generation.
- Generate intermediate slide plans as reviewable text artifacts.
- A plan may condense slide text, but not rewrite source Markdown.
- Each slide records source references back to narrative sections.
- Embedded images use paths relative to the Markdown file.
- Resolve image assets relative to the checked-out Markdown source.
- Record GitHub source permalink at an immutable commit where possible.
- Mathematical expressions use source LaTeX without changing meaning.
- If space is insufficient, split or request review; never silently omit evidence.

## Target: style layering
- skills/slide-core/SKILL.md defines universal slide composition rules.
- Read skills/slide-core/references/presentation-style.md for story-led presentation standards: one takeaway per slide, large sans-serif type, generous whitespace, minimal bullets and high contrast.
- Treat these as planning/review targets; do not claim baseline implements automatic animation, reveal, video, speaker notes, or visual QA.
- Avoid recurring logos/dates and nonessential footer elements by default; context-specific requirements need explicit justification.
- styles/*.yaml define contextual visual profiles.
- Examples are company, master's thesis, and lab presentation.
- Style profiles may change background, colors, typography, logo and footer.
- Style profiles must not silently change facts, formulas or citations.
- Prefer a compact set of stable reusable slide layouts.
- Review visual output with a human in ONLYOFFICE.
- Keep styling independent from the source story.

## AI vs human responsibilities
- AI reviews Markdown with the author before drafting slide content.
- AI proposes slide segmentation, titles, concise copy and layout selection.
- AI must cite each slide claim and asset back to the source Markdown.
- Automated QA checks assets, equations, layout warnings and source coverage.
- Humans approve the narrative, conclusions, layout and final PPTX.
- Review feedback should be translated into changes in source or profile.
- Never silently modify an approved narrative while applying a profile.
