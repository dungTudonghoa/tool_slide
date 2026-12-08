from pathlib import Path
from docx import Document
from .errors import SlideToolError

def extract_fields(path: str | Path) -> dict[str, str]:
    try:
        document = Document(str(path))
    except Exception as exc:
        raise SlideToolError(f"Cannot read DOCX: {exc}") from exc
    result = {}
    slide = field = None
    lines = []
    def flush():
        if field is None:
            return
        key = f"{slide}.{field}"
        value = "\n".join(lines).strip()
        if key in result or not value:
            raise SlideToolError(f"Duplicate or empty DOCX field: {key}")
        result[key] = value
    for paragraph in document.paragraphs:
        value = paragraph.text.strip()
        if paragraph.style.name.startswith("Heading 1") and value.startswith("SLIDE: "):
            flush()
            slide, field, lines = value[7:].strip(), None, []
        elif paragraph.style.name.startswith("Heading 2") and value.startswith("FIELD: "):
            flush()
            if not slide:
                raise SlideToolError("FIELD before SLIDE")
            field, lines = value[7:].strip(), []
        elif value and field:
            lines.append(value)
    flush()
    if not result:
        raise SlideToolError("No DOCX fields: use SLIDE: and FIELD: headings")
    return result
