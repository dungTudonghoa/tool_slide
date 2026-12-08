import re
from pathlib import Path
from pptx import Presentation
from .errors import SlideToolError

PATTERN = re.compile(r"\{\{([A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)\}\}")

def walk(shapes):
    for shape in shapes:
        if shape.shape_type == 6:
            yield from walk(shape.shapes)
        else:
            yield shape

def frames(deck):
    for slide in deck.slides:
        for shape in walk(slide.shapes):
            if shape.has_text_frame:
                yield shape.text_frame
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        yield cell.text_frame

def placeholders(deck):
    return set(k for f in frames(deck) for k in PATTERN.findall(f.text))

def fill_template(source, fields, output, strict=True):
    if Path(source).resolve() == Path(output).resolve():
        raise SlideToolError("Output must differ from original template")
    try:
        deck = Presentation(str(source))
    except Exception as exc:
        raise SlideToolError(f"Cannot open PPTX template (encrypted?): {exc}") from exc
    required = placeholders(deck)
    missing, unused = required - fields.keys(), fields.keys() - required
    if missing:
        raise SlideToolError(f"Missing fields: {sorted(missing)}")
    if unused and strict:
        raise SlideToolError(f"Unused fields: {sorted(unused)}")
    count = 0
    for frame in frames(deck):
        for para in frame.paragraphs:
            for run in para.runs:
                for name in PATTERN.findall(run.text):
                    run.text = run.text.replace("{{" + name + "}}", fields[name])
                    count += 1
    if placeholders(deck):
        raise SlideToolError("Unresolved placeholders; keep marker in one text run")
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    deck.save(str(output))
    return count
