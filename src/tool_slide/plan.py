"""An editable handoff between source Markdown review and PPTX rendering."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from urllib.parse import quote, urlparse
from .errors import SlideToolError
from .markdown_reader import Section, read_story

FORMAT = "tool-slide-plan-v1"


def git_output(directory: Path, *args: str) -> str | None:
    result = subprocess.run(
        ["git", "-C", str(directory), *args],
        capture_output=True, text=True, check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def github_remote(remote: str | None) -> str | None:
    if not remote:
        return None
    if remote.startswith("git@github.com:"):
        path = remote.split(":", 1)[1]
    else:
        parsed = urlparse(remote)
        if parsed.hostname != "github.com" or parsed.scheme not in {"https", "ssh"}:
            return None
        path = parsed.path.lstrip("/")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+(?:\.git)?", path):
        return None
    return "https://github.com/" + path.removesuffix(".git")


def source_info(source: Path, plan_file: Path) -> dict:
    info = {
        "path": os.path.relpath(source, plan_file.parent),
        "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    }
    root = git_output(source.parent, "rev-parse", "--show-toplevel")
    if not root:
        return info
    origin = github_remote(git_output(source.parent, "remote", "get-url", "origin"))
    revision = git_output(source.parent, "rev-parse", "HEAD")
    if origin and revision:
        relative = source.relative_to(Path(root)).as_posix()
        info["git"] = {
            "repository": origin,
            "commit": revision,
            "permalink": f"{origin}/blob/{revision}/{quote(relative, safe='/')}",
        }
    return info


def create_plan(source: str | Path, output: str | Path) -> dict:
    source, output = Path(source).resolve(), Path(output).resolve()
    if source == output or output.exists():
        raise SlideToolError("Plan output must be a new file separate from the story")
    sections = read_story(source)
    slides = []
    for index, section in enumerate(sections, 1):
        slides.append({
            "id": f"draft-{index:02}",
            "source_line": section.source_line,
            "source_heading": section.title,
            "title": section.title,
            "body": section.body,
            "images": [os.path.relpath(p, source.parent) for p in section.images],
            "equations": section.equations,
            "evidence_urls": section.references,
        })
    plan = {"format": FORMAT, "source": source_info(source, output), "slides": slides}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return plan


def validated_sections(plan_path: str | Path) -> tuple[Path, list[Section]]:
    plan_path = Path(plan_path).resolve()
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        source_meta, draft_slides = plan["source"], plan["slides"]
        source = (plan_path.parent / source_meta["path"]).resolve()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise SlideToolError(f"Cannot read slide plan: {exc}") from exc
    if plan.get("format") != FORMAT or not isinstance(draft_slides, list):
        raise SlideToolError("Unsupported slide plan format")
    if hashlib.sha256(source.read_bytes()).hexdigest() != source_meta["sha256"]:
        raise SlideToolError("Markdown source changed; review and regenerate the plan")
    originals = {section.source_line: section for section in read_story(source)}
    slides = []
    for draft in draft_slides:
        try:
            original = originals[draft["source_line"]]
            if draft["source_heading"] != original.title:
                raise SlideToolError("Slide provenance heading does not match source")
            paths = [(source.parent / name).resolve() for name in draft["images"]]
            if not set(map(str, paths)).issubset(set(original.images)):
                raise SlideToolError("Slide references an image absent from its source section")
            if any(eq not in original.equations for eq in draft["equations"]):
                raise SlideToolError("Slide contains an equation absent from its source section")
            if any(url not in original.references for url in draft["evidence_urls"]):
                raise SlideToolError("Slide contains an evidence link absent from its source section")
            slides.append(Section(draft["title"], original.source_line,
                                  draft["body"], list(map(str, paths)),
                                  draft["equations"], draft["evidence_urls"]))
        except (KeyError, TypeError, ValueError) as exc:
            raise SlideToolError(f"Invalid slide plan entry: {exc}") from exc
    if not slides:
        raise SlideToolError("Plan has no slides")
    return source, slides
