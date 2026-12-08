import pytest
from docx import Document
from pptx import Presentation
from tool_slide.docx_reader import extract_fields
from tool_slide.template import fill_template
from tool_slide.errors import SlideToolError

def test_docx_to_existing_pptx(tmp_path):
    source = tmp_path / "input.docx"
    template = tmp_path / "template.pptx"
    output = tmp_path / "out.pptx"
    document = Document()
    document.add_heading("SLIDE: intro", 1)
    document.add_heading("FIELD: title", 2)
    document.add_paragraph("Bài toán phân phối Uber")
    document.save(source)
    presentation = Presentation()
    slide = presentation.slides.add_slide(presentation.slide_layouts[6])
    slide.shapes.add_textbox(0, 0, 4000000, 1000000).text = "{{intro.title}}"
    presentation.save(template)
    assert fill_template(template, extract_fields(source), output) == 1
    assert Presentation(output).slides[0].shapes[0].text == "Bài toán phân phối Uber"
    assert Presentation(template).slides[0].shapes[0].text == "{{intro.title}}"

def test_no_overwrite(tmp_path):
    p = tmp_path / "template.pptx"
    Presentation().save(p)
    with pytest.raises(SlideToolError, match="Output must differ"):
        fill_template(p, {}, p)

def test_missing_mapping_fails_before_writing(tmp_path):
    template = tmp_path / 'template.pptx'
    out = tmp_path / 'result.pptx'
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.shapes.add_textbox(0, 0, 4000000, 1000000).text = '{{intro.title}}'
    prs.save(template)
    with pytest.raises(SlideToolError, match='Missing fields'):
        fill_template(template, {}, out)
    assert not out.exists()

def test_unused_mapping_rejected(tmp_path):
    template = tmp_path / 'empty.pptx'
    Presentation().save(template)
    with pytest.raises(SlideToolError, match='Unused fields'):
        fill_template(template, {'intro.title': 'x'}, tmp_path/'result.pptx')
