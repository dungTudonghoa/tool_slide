# tool_slide

Local **DOCX → existing PPTX template** content filler. Authors write content in ONLYOFFICE Word; designers maintain PowerPoint templates in ONLYOFFICE. The tool replaces marked text only and produces a new, editable `.pptx`.

## Getting started

```bash
uv sync --extra test
uv run tool-slide inspect template.pptx
uv run tool-slide fill --docx content.docx --template template.pptx --output output/result.pptx
uv run pytest -q
```

Or use `python -m pip install -e '.[test]'` in your virtual environment.

## Explicit mapping example

Create the Word document with this structure (using real Word heading styles, not just bold text):

- **Heading 1:** `SLIDE: intro`
- **Heading 2:** `FIELD: title`
- **Normal:** `Phương pháp phân phối của Uber`
- **Heading 2:** `FIELD: summary`
- **Normal:** `Ghép cặp tài xế và hành khách theo thời gian thực`

In the existing PowerPoint template, insert `{{intro.title}}` and `{{intro.summary}}` into the desired text boxes. Keep each marker in one formatting run. The tool replaces those tokens without recreating the slide.

## Safety and limitations

The tool **never writes into the source PPTX**. Encrypted `.pptx` or `.docx` cannot be read; use an authorized Save As copy from ONLYOFFICE if necessary. It does not automatically split slides, rewrite text, choose destinations, change layout, resize overflowing text, or process images/charts in the MVP. Open the result in ONLYOFFICE to verify visual quality.

Read [AGENT.md](AGENT.md) first. Architecture, requirements, contracts, deployment, and ADRs live in [docs/](docs/). `src/` is the ground truth for actual functionality.
