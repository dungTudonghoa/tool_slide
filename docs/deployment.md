# Deployment and testing

Requires local Python 3.10+, `uv`, and the project checkout. Run `uv sync --extra test`, `uv run pytest -q`, `uv run tool-slide inspect story.md`, or `uv run tool-slide render --source story.md --output build/deck.pptx`.

Open output PPTX in ONLYOFFICE for visual review; beware that the baseline displays LaTeX literally and does not detect overflow. Source Markdown and relative images remain unchanged. No server setup or password bypass is supported.
