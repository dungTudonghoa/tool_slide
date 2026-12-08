# Local setup

Requires Python >=3.10 and uv:

~~~bash
uv sync --extra test
uv run pytest -q
uv run tool-slide inspect /path/to/project/story.md
uv run tool-slide plan --source /path/to/project/story.md --output build/plan.json
uv run tool-slide render --plan build/plan.json --output build/slides.pptx
~~~

Source repository containing Markdown and local relative images must be checked out. No direct remote image download. GitHub provenance requires origin and commit; local changes are hashed but permalink points at last commit. Plan can be edited/reviewed before rendering; changes to Markdown invalidate the plan.

Open PPTX in ONLYOFFICE for visual review. Native equations, styling and overflow QA are not implemented.
