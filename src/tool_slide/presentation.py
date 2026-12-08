"""Minimal Markdown source-grounded slides; advanced AI planning is future work."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from .errors import SlideToolError
from .markdown_reader import read_story


def add_section(deck, section):
    slide = deck.slides.add_slide(deck.slide_layouts[5])
    slide.shapes.title.text = section.title
    text = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(7.2), Inches(4.6))
    frame = text.text_frame
    frame.word_wrap = True
    for index, line in enumerate(section.body):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.font.size = Pt(20)
    # Preserve equations as literal LaTeX rather than silently misrender math.
    for latex in section.equations:
        paragraph = frame.add_paragraph()
        paragraph.text = f'LaTeX: {latex}'
        paragraph.font.size = Pt(16)
    for index, source in enumerate(section.images[:2]):
        slide.shapes.add_picture(source, Inches(8.4), Inches(1.5 + index * 2.55), width=Inches(4.2))
    return slide


def render_story(source: str, output: str) -> int:
    if Path(source).resolve() == Path(output).resolve():
        raise SlideToolError('Cannot overwrite source Markdown')
    sections = read_story(source)
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)
    for section in sections:
        add_section(deck, section)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    deck.save(output)
    return len(sections)
