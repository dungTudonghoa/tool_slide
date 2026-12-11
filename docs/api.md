# CLI and interfaces

~~~bash
tool-slide inspect /checkout/story.md
tool-slide plan --source /checkout/story.md --output build/plan.json
tool-slide render --plan build/plan.json --output build/slides.pptx
tool-slide render --source /checkout/story.md --output build/slides.pptx
~~~

Plan creates a **new** JSON file and refuses overwriting an existing one. Render with plan checks source SHA and validates media/math/evidence references. --plan and --source are mutually exclusive.

Python API: read_story(path), create_plan(source, output), validated_sections(plan_path), render_plan(plan_path, output).

No GitHub download, gRPC or web service is provided. Consumer must clone or check out the source project locally. Automated AI Markdown reviews, profile application and visual QA are planned.
