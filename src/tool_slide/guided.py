"""Human-gated, one-slide-at-a-time image workflow for Markdown stories."""
import hashlib
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from .errors import SlideToolError
from .markdown_reader import read_story
from .plan import source_info

OUTLINE_FORMAT = "tool-slide-outline-v1"
SKETCH_FORMAT = "tool-slide-sketch-v1"
COPY_FORMAT = "tool-slide-copy-v1"
CANVAS = (1600, 900)


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SlideToolError(f"Cannot read JSON {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise SlideToolError(f"Expected JSON object: {path}")
    return data


def _write_new(path: Path, data: dict) -> None:
    if path.exists():
        raise SlideToolError(f"Output already exists; choose a new path: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _resolve_link(parent: Path, link: dict, label: str) -> Path:
    try:
        path = (parent / link["path"]).resolve()
        if _hash(path) != link["sha256"]:
            raise SlideToolError(f"{label} changed; review and recreate dependent files")
        return path
    except (KeyError, TypeError, OSError) as exc:
        raise SlideToolError(f"Invalid {label} reference: {exc}") from exc


def _link(from_dir: Path, target: Path) -> dict:
    return {"path": os.path.relpath(target, from_dir), "sha256": _hash(target)}


def _outline_source(outline_path: Path, data: dict):
    if data.get("format") != OUTLINE_FORMAT:
        raise SlideToolError("Unsupported outline format")
    source = _resolve_link(outline_path.parent, data.get("source", {}), "Markdown source")
    sections = {item.source_line: item for item in read_story(source)}
    topics = data.get("topics")
    if not isinstance(topics, list) or not 1 <= len(topics) <= 4:
        raise SlideToolError("Approved outline must have 1-4 major topics")
    for topic in topics:
        if not isinstance(topic, dict) or not str(topic.get("title", "")).strip():
            raise SlideToolError("Every topic needs a title")
        lines = topic.get("source_lines")
        if not isinstance(lines, list) or not lines or any(
            not isinstance(line, int) or line not in sections for line in lines
        ):
            raise SlideToolError("Topic source_lines must identify Markdown headings")
    return source, sections


def propose_outline(source: str | Path, output: str | Path) -> dict:
    source, output = Path(source).resolve(), Path(output).resolve()
    if source == output:
        raise SlideToolError("Cannot overwrite Markdown source")
    sections = read_story(source)
    headings = [(line_num, line) for line_num, line in enumerate(
        source.read_text(encoding="utf-8").splitlines(), 1
    ) if line.startswith("# ") or line.startswith("## ")]
    top = [line for line, title in headings if title.startswith("# ")]
    selected = top if len(top) > 1 else [line for line, _ in headings if line not in top]
    if not selected:
        selected = [s.source_line for s in sections]
    by_line = {section.source_line: section for section in sections}
    candidates = [{"title": by_line[line].title, "source_line": line} for line in selected]
    topics = [{"title": item["title"], "source_lines": [item["source_line"]]}
              for item in candidates] if len(candidates) <= 4 else []
    data = {
        "format": OUTLINE_FORMAT,
        "source": source_info(source, output),
        "approved": False,
        "candidates": candidates,
        "topics": topics,
        "instruction": "Review/reorganize into at most 4 major topics; set approved=true only after human approval.",
    }
    _write_new(output, data)
    return data


def _load_approved_outline(path: Path):
    data = _read(path)
    source, sections = _outline_source(path, data)
    if data.get("approved") is not True:
        raise SlideToolError("Approve outline.json before sketching a slide")
    return data, source, sections


def _default_elements():
    return [
        {"id": "headline", "kind": "text", "x": 100, "y": 65, "width": 1400,
         "height": 150, "font": "DejaVuSans.ttf", "font_size_pt": 36, "color": "#161616"},
        {"id": "visual", "kind": "image", "x": 100, "y": 260, "width": 860,
         "height": 550, "fit": "contain"},
        {"id": "message", "kind": "text", "x": 1010, "y": 300, "width": 490,
         "height": 440, "font": "DejaVuSans.ttf", "font_size_pt": 26, "color": "#161616"},
    ]


def _validate_sketch(path: Path, require_approval: bool):
    data = _read(path)
    if data.get("format") != SKETCH_FORMAT:
        raise SlideToolError("Unsupported sketch format")
    outline_path = _resolve_link(path.parent, data.get("outline", {}), "Outline")
    outline, source, sections = _load_approved_outline(outline_path)
    topic_index = data.get("topic_index")
    if type(topic_index) is not int or not 1 <= topic_index <= len(outline["topics"]):
        raise SlideToolError("Sketch topic_index is invalid")
    if data.get("canvas") != {"width": CANVAS[0], "height": CANVAS[1], "background": "#FFFFFF"}:
        raise SlideToolError("Use the supported 1600x900 white canvas")
    elements = data.get("elements")
    if not isinstance(elements, list) or not elements:
        raise SlideToolError("Sketch needs layout elements")
    seen = set()
    for element in elements:
        if not isinstance(element, dict) or element.get("kind") not in {"text", "image"}:
            raise SlideToolError("Each element requires kind=text or kind=image")
        key = element.get("id")
        if not isinstance(key, str) or not key or key in seen:
            raise SlideToolError("Each element needs a unique, nonempty id")
        seen.add(key)
        x, y, w, h = (element.get(k) for k in ("x", "y", "width", "height"))
        if not all(type(n) is int for n in (x, y, w, h)) or min(x, y) < 0 or min(w, h) <= 0 or x+w > CANVAS[0] or y+h > CANVAS[1]:
            raise SlideToolError(f"Layout element {key} is outside canvas")
        if element["kind"] == "text" and (not isinstance(element.get("font_size_pt"), int) or not 10 <= element["font_size_pt"] <= 80):
            raise SlideToolError(f"Text element {key} needs font_size_pt from 10 to 80")
    if require_approval and data.get("approved") is not True:
        raise SlideToolError("Approve this one slide's sketch before adding its content")
    return data, outline, source, sections


def create_sketch(outline: str | Path, topic: int, output: str | Path, image: str | Path) -> dict:
    outline, output, image = Path(outline).resolve(), Path(output).resolve(), Path(image).resolve()
    if output.exists() or image.exists():
        raise SlideToolError("Sketch JSON and wireframe PNG must both use new output paths")
    data, _, _ = _load_approved_outline(outline)
    if not 1 <= topic <= len(data["topics"]):
        raise SlideToolError("Topic number is outside approved outline")
    layout = {
        "format": SKETCH_FORMAT,
        "outline": _link(output.parent, outline),
        "topic_index": topic,
        "topic_title": data["topics"][topic-1]["title"],
        "approved": False,
        "canvas": {"width": CANVAS[0], "height": CANVAS[1], "background": "#FFFFFF"},
        "elements": _default_elements(),
        "instruction": "Edit zones and fonts, redraw wireframe, then set approved=true. Only one slide at a time.",
    }
    _write_new(output, layout)
    draw_sketch(output, image)
    return layout


def _font(element: dict):
    size = round(element.get("font_size_pt", 26) * 4 / 3)
    family = element.get("font", "DejaVuSans.ttf")
    try:
        return ImageFont.truetype(family, size)
    except OSError as exc:
        raise SlideToolError(f"Font unavailable: {family}; choose an installed TrueType font") from exc


def _image_new(path: Path):
    if path.exists():
        raise SlideToolError(f"Image output exists; choose another path: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    return Image.new("RGB", CANVAS, "#FFFFFF")


def draw_sketch(spec: str | Path, image: str | Path) -> None:
    spec, image = Path(spec).resolve(), Path(image).resolve()
    data, _, source, _ = _validate_sketch(spec, False)
    if image in {spec, source}:
        raise SlideToolError("Cannot overwrite source or sketch")
    canvas = _image_new(image)
    pen = ImageDraw.Draw(canvas)
    small = ImageFont.truetype("DejaVuSans.ttf", 21)
    for element in data["elements"]:
        x, y, w, h = (element[k] for k in ("x", "y", "width", "height"))
        pen.rectangle((x, y, x+w, y+h), outline="#68768A", width=3)
        if element["kind"] == "image":
            pen.line((x, y, x+w, y+h), fill="#C0C7D2", width=2)
            pen.line((x+w, y, x, y+h), fill="#C0C7D2", width=2)
            pen.text((x+15, y+16), f"IMAGE: {element['id']}", font=small, fill="#38465A", stroke_width=2, stroke_fill="white")
        else:
            text = f"TEXT: {element['id']}\n{element.get('font', 'sans')} | {element['font_size_pt']} pt"
            pen.multiline_text((x+16, y+12), text, font=small, fill="#34445B", spacing=8)
    canvas.save(image, format="PNG")


def create_copy(sketch: str | Path, output: str | Path) -> dict:
    sketch, output = Path(sketch).resolve(), Path(output).resolve()
    data, outline, source, sections = _validate_sketch(sketch, True)
    topic = outline["topics"][data["topic_index"]-1]
    chosen = [sections[number] for number in topic["source_lines"]]
    item = {
        "format": COPY_FORMAT,
        "sketch": _link(output.parent, sketch),
        "text": {e["id"]: "" for e in data["elements"] if e["kind"] == "text"},
        "images": {e["id"]: "" for e in data["elements"] if e["kind"] == "image"},
        "source_excerpt": {
            "headings": [s.title for s in chosen],
            "paragraphs": [part for s in chosen for part in s.body],
            "equations": [eq for s in chosen for eq in s.equations],
            "images": [os.path.relpath(p, source.parent) for s in chosen for p in s.images],
            "evidence_urls": [url for s in chosen for url in s.references],
        },
        "instruction": "AI/human: choose concise, evidence-grounded copy for THIS slide only. Fill text and images; do not invent facts.",
    }
    _write_new(output, item)
    return item


def _wrap_text(draw, text, font, width):
    lines = []
    for raw in text.split("\n"):
        current = ""
        for word in raw.split():
            next_line = f"{current} {word}".strip()
            if draw.textbbox((0, 0), next_line, font=font)[2] <= width:
                current = next_line
            elif current:
                lines.append(current)
                current = word
            else:
                raise SlideToolError("One word is wider than its text box; reduce font or revise copy")
        lines.append(current)
    return lines


def _draw_copy_text(canvas, draw, element, value):
    font = _font(element)
    x, y, w, h = (element[k] for k in ("x", "y", "width", "height"))
    lines = _wrap_text(draw, value, font, w)
    line_height = round(font.size * 1.33)
    if len(lines) * line_height > h:
        raise SlideToolError(f"Text overflows '{element['id']}'; shorten text or edit approved layout")
    for line in lines:
        draw.text((x, y), line, font=font, fill=element.get("color", "#111111"))
        y += line_height


def render_preview(copy: str | Path, output: str | Path) -> None:
    copy, output = Path(copy).resolve(), Path(output).resolve()
    data = _read(copy)
    if data.get("format") != COPY_FORMAT:
        raise SlideToolError("Unsupported copy format")
    sketch = _resolve_link(copy.parent, data.get("sketch", {}), "Sketch")
    layout, outline, source, sections = _validate_sketch(sketch, True)
    allowed = set()
    topic = outline["topics"][layout["topic_index"]-1]
    for line in topic["source_lines"]:
        allowed.update(sections[line].images)
    if output in {source, sketch, copy}:
        raise SlideToolError("Cannot overwrite source or review data")
    canvas = _image_new(output)
    pen = ImageDraw.Draw(canvas)
    for element in layout["elements"]:
        key = element["id"]
        if element["kind"] == "text":
            value = data.get("text", {}).get(key)
            if not isinstance(value, str) or not value.strip():
                raise SlideToolError(f"Missing chosen text for {key}")
            _draw_copy_text(canvas, pen, element, value.strip())
        else:
            rel = data.get("images", {}).get(key)
            if not isinstance(rel, str) or not rel:
                raise SlideToolError(f"Missing chosen image for {key}; remove the image zone if unused")
            asset = (source.parent / rel).resolve()
            if str(asset) not in allowed:
                raise SlideToolError(f"Image '{rel}' not present in this topic's approved Markdown")
            x, y, w, h = (element[k] for k in ("x", "y", "width", "height"))
            with Image.open(asset) as original:
                picture = ImageOps.contain(original.convert("RGB"), (w, h))
                canvas.paste(picture, (x+(w-picture.width)//2, y+(h-picture.height)//2))
    canvas.save(output, format="PNG")
