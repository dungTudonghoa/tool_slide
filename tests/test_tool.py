from pathlib import Path
import pytest
from pptx import Presentation
from tool_slide.errors import SlideToolError
from tool_slide.markdown_reader import read_story
from tool_slide.presentation import render_story


def test_markdown_story_to_pptx(tmp_path):
    src = tmp_path / 'story.md'
    src.write_text('# Bài toán Uber\nLý do cần điều phối.\n\n## TOPSIS\n$$C_i = D_i^- / (D_i^+ + D_i^-)$$\n', encoding='utf-8')
    out = tmp_path / 'slides.pptx'
    assert render_story(str(src), str(out)) == 2
    prs = Presentation(out)
    assert len(prs.slides) == 2
    assert 'TOPSIS' in prs.slides[1].shapes.title.text
    assert 'LaTeX:' in '\n'.join(s.text for s in prs.slides[1].shapes if s.has_text_frame)
    assert src.read_text(encoding='utf-8').startswith('# Bài toán')


def test_missing_image_fails(tmp_path):
    src = tmp_path / 'story.md'
    src.write_text('# Sample\n![Plot](missing.png)', encoding='utf-8')
    with pytest.raises(SlideToolError, match='Missing Markdown image'):
        read_story(src)


def test_empty_markdown_fails(tmp_path):
    src = tmp_path / 'story.md'
    src.write_text('No headings', encoding='utf-8')
    with pytest.raises(SlideToolError, match='heading'):
        read_story(src)


def test_unclosed_equation_fails(tmp_path):
    src = tmp_path / 'story.md'
    src.write_text('# Sample\n$$\nx+y', encoding='utf-8')
    with pytest.raises(SlideToolError, match='Unclosed'):
        read_story(src)
