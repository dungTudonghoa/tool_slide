# AGENT.md — Rules for AI and human contributors

## Purpose
- This repository fills an existing editable PPTX with text authored in ONLYOFFICE DOCX.
- The PowerPoint template owns layout; DOCX owns prose.
- Never generate a new slide layout implicitly.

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
- Never guess which DOCX paragraph belongs to which slide.
- Require exact marker mappings.
- Ask the human when required intent is truly ambiguous.
- Do not expand scope without approval.
- Do not introduce AI rewriting automatically.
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
- PPTX and DOCX are operational input/output, not documentation artifacts.
- Avoid sensitive screenshots or real presentation content in repository.

## MVP behavior
- Read DOCX authored in ONLYOFFICE.
- Use Heading 1 SLIDE: id to denote slide data.
- Use Heading 2 FIELD: key to denote a text field.
- Fill {{id.key}} inside PPTX text boxes.
- Keep each marker in a single text run.
- Support markers in table cells.
- Report missing and unused fields.
- Produce a separate editable PPTX.
- Use only local file operations.

## Non-goals
- No generation of a new presentation from Markdown.
- No automatic slide splitting or content synthesis.
- No model-dependent inference.
- No internal ONLYOFFICE plugin at this phase.
- No network API, gRPC or protobuf service.
- No password bypass or decryption of protected documents.
- No automatic overflow correction.
- No theme or image replacement.

## Safety
- Never overwrite source PPTX.
- Never overwrite source DOCX.
- Never commit private documents.
- Do not print secrets.
- Do not attempt to bypass document protection.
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
- Use synthetic DOCX and PPTX fixtures.
- Test valid replacement.
- Test missing mappings.
- Test unused mappings.
- Test overwrite protection.
- Test duplicate fields.
- Test that source template stays unchanged.
- Do not claim visual fidelity from unit tests alone.

## Human AI workflow
- Human runs and debugs on the actual workstation.
- Human provides error logs and stack traces.
- AI analyzes logs and proposes fixes.
- Human verifies and applies proposed changes.
- Human visually checks generated slide layouts in ONLYOFFICE.
- AI reports what is unverified.
- AI should not claim remote actions it has not performed.

## Architecture
- DOCX reader extracts mapped text.
- PPTX scanner discovers placeholders.
- Validator compares mappings.
- Filler replaces whole marker text runs.
- PPTX output is a new file.
- CLI reports status and errors.
- No database or network is necessary.

## Documentation maintenance
- Update README for changed user workflows.
- Update docs/architect.md for new modules.
- Update docs/design.md for layout behavior.
- Update docs/requirement.md for scope.
- Update docs/api.md for interface changes.
- Update docs/data-format.md for marker syntax.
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
- Use ONLYOFFICE for authoring and visual review.
- Clearly report encrypted or malformed inputs.

## Definition of done
- Mapped DOCX content appears in PPTX output.
- Original deck is preserved.
- Result remains editable.
- Mapping failures are understandable.
- Source and docs agree.
- Unit tests pass.
- Human visual verification is noted.
- New behavior is within scope.

## Review checklist
- Is feature explicitly requested?
- Does mapping remain deterministic?
- Are source files immutable?
- Are errors understandable?
- Is rationale documented?
- Is regression testing present?
- Can human reproduce the workflow?
- Did we avoid hidden behavior?

