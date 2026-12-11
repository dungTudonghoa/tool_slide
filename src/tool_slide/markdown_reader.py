"""Parse a Markdown presentation story without inventing source claims."""
import re
from dataclasses import dataclass, field
from pathlib import Path
from .errors import SlideToolError

IMAGE = re.compile(r'!\[([^]]*)\]\(([^)]+)\)')
LINK = re.compile(r'(?<!!)\[[^]]+\]\((https?://[^)]+)\)')

@dataclass
class Section:
    title: str
    source_line: int
    body: list[str] = field(default_factory=list)
    images: list[str] = field(default_factory=list)
    equations: list[str] = field(default_factory=list)
    references: list[str] = field(default_factory=list)


def read_story(path: str | Path) -> list[Section]:
    path = Path(path)
    try:
        lines = path.read_text(encoding='utf-8').splitlines()
    except OSError as exc:
        raise SlideToolError(f'Cannot read Markdown: {exc}') from exc
    sections = []
    current = None
    in_equation = False
    math_lines = []
    for line_number, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith('# ') or stripped.startswith('## '):
            if in_equation:
                raise SlideToolError('Unclosed display equation')
            current = Section(stripped.lstrip('# ').strip(), line_number)
            sections.append(current)
        elif not current or not stripped:
            continue
        elif stripped.startswith('$$'):
            if stripped.endswith('$$') and len(stripped) > 4:
                current.equations.append(stripped[2:-2].strip())
            elif in_equation:
                current.equations.append('\n'.join(math_lines))
                in_equation, math_lines = False, []
            else:
                in_equation = True
        elif in_equation:
            math_lines.append(line)
        else:
            images = IMAGE.findall(line)
            for _, relative in images:
                if relative.startswith(('https://', 'http://')):
                    raise SlideToolError('Remote images require a local checkout and relative path')
                target = (path.parent / relative).resolve()
                if not target.is_file():
                    raise SlideToolError(f'Missing Markdown image on line {line_number}: {relative}')
                if target.suffix.lower() not in {'.png', '.jpg', '.jpeg'}:
                    raise SlideToolError(f'Image type not yet supported in PPTX MVP: {relative}')
                current.images.append(str(target))
            current.references.extend(LINK.findall(stripped))
            rest = IMAGE.sub('', stripped).strip()
            if rest:
                current.body.append(rest)
    if in_equation:
        raise SlideToolError('Unclosed display equation')
    if not sections:
        raise SlideToolError('No Markdown heading found (use # or ##)')
    return sections
