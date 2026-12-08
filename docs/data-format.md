# Data format

- Source: UTF-8 `story.md`, Markdown headings `#` and `##`, body paragraphs, optional images `![alt](assets/plot.png)` and display LaTeX `$$...$$`.
- Image references resolve relative to the source file; baseline currently accepts PNG and JPEG.
- Planned intermediate slide plan records source spans/IDs, concise title, bullets, equations, used images, and layout role in a text-based YAML or JSON file.
- Style profiles are YAML files independent of story content.
- Output: editable PPTX plus future QA/previews. Preserve original source and assets.

Current parser and renderer are authoritative for exactly what is supported.
