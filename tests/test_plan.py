import json
import subprocess
import pytest
from PIL import Image
from pptx import Presentation
from tool_slide.errors import SlideToolError
from tool_slide.markdown_reader import read_story
from tool_slide.plan import create_plan, github_remote, validated_sections
from tool_slide.presentation import render_plan


def test_plan_tracks_evidence_and_images(tmp_path):
    source = tmp_path / "story.md"
    (tmp_path / "assets").mkdir()
    Image.new("RGB", (10, 10), "white").save(tmp_path / "assets" / "plot.png")
    source.write_text(
        "# Findings\nEvidence from [experiment](https://github.com/owner/repo/blob/a/report.md)\n"
        "![Plot](assets/plot.png)\n$$x + y$$\n", encoding="utf-8"
    )
    plan_file = tmp_path / "plan.json"
    plan = create_plan(source, plan_file)
    assert plan["source"]["sha256"]
    assert plan["slides"][0]["evidence_urls"] == [
        "https://github.com/owner/repo/blob/a/report.md"
    ]
    assert plan["slides"][0]["images"] == ["assets/plot.png"]
    assert validated_sections(plan_file)[1][0].equations == ["x + y"]
    out = tmp_path / "result.pptx"
    assert render_plan(str(plan_file), str(out)) == 1
    assert len(Presentation(out).slides[0].shapes) >= 3


def test_plan_editable_copy_without_source_mutation(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("# Research\nA long research explanation.\n", encoding="utf-8")
    plan_file = tmp_path / "plan.json"
    create_plan(source, plan_file)
    data = json.loads(plan_file.read_text(encoding="utf-8"))
    data["slides"][0]["body"] = ["Condensed wording for slide."]
    plan_file.write_text(json.dumps(data), encoding="utf-8")
    out = tmp_path / "slides.pptx"
    render_plan(str(plan_file), str(out))
    text = "\n".join(shape.text for shape in Presentation(out).slides[0].shapes
                     if shape.has_text_frame)
    assert "Condensed wording" in text
    assert "long research explanation" in source.read_text(encoding="utf-8")


def test_source_change_invalidates_plan(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("# Research\nFirst result.\n", encoding="utf-8")
    plan_file = tmp_path / "plan.json"
    create_plan(source, plan_file)
    source.write_text("# Research\nChanged result.\n", encoding="utf-8")
    with pytest.raises(SlideToolError, match="source changed"):
        validated_sections(plan_file)


def test_plan_rejects_fabricated_assets_and_equations(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("# Research\n$$E=mc^2$$\n", encoding="utf-8")
    plan_file = tmp_path / "plan.json"
    create_plan(source, plan_file)
    data = json.loads(plan_file.read_text(encoding="utf-8"))
    data["slides"][0]["equations"] = ["E=0"]
    plan_file.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(SlideToolError, match="equation absent"):
        validated_sections(plan_file)


def test_rejects_remote_images(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("# Research\n![bad](https://example.org/photo.png)\n",
                      encoding="utf-8")
    with pytest.raises(SlideToolError, match="Remote images"):
        read_story(source)


def test_github_metadata_pins_commit(tmp_path):
    repo = tmp_path / "project"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)
    subprocess.run(["git", "-C", str(repo), "config", "user.email", "test@example.org"],
                   check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "origin",
                    "https://github.com/example/science.git"], check=True)
    source = repo / "story.md"
    source.write_text("# Report\nSource-grounded report.\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(repo), "add", "story.md"], check=True)
    subprocess.run(["git", "-C", str(repo), "commit", "-qm", "example"], check=True)
    plan = create_plan(source, tmp_path / "plan.json")
    assert plan["source"]["git"]["repository"] == "https://github.com/example/science"
    assert plan["source"]["git"]["commit"] in plan["source"]["git"]["permalink"]
    assert plan["source"]["git"]["permalink"].endswith("/story.md")


def test_github_url_validation():
    assert github_remote("git@github.com:org/repo.git") == "https://github.com/org/repo"
    assert github_remote("https://elsewhere.example/org/repo.git") is None


def test_plan_cannot_overwrite_existing_file(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("# Heading\nText", encoding="utf-8")
    output = tmp_path / "plan.json"
    output.write_text("sentinel", encoding="utf-8")
    with pytest.raises(SlideToolError, match="new file"):
        create_plan(source, output)
    assert output.read_text(encoding="utf-8") == "sentinel"
