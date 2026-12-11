"""CLI with a human-approved one-slide PNG workflow and legacy PPTX commands."""
import argparse
import json
import sys
from .errors import SlideToolError
from .guided import create_copy, create_sketch, draw_sketch, propose_outline, render_preview
from .markdown_reader import read_story
from .plan import create_plan
from .presentation import render_plan, render_story


def parser_for_cli():
    parser = argparse.ArgumentParser(description="Review outline -> sketch one slide -> preview one PNG")
    commands = parser.add_subparsers(dest="command", required=True)
    inspect = commands.add_parser("inspect")
    inspect.add_argument("source")
    outline = commands.add_parser("outline", help="Propose at most 4 major topics for human approval")
    outline.add_argument("--source", required=True)
    outline.add_argument("--output", required=True)
    sketch = commands.add_parser("sketch", help="Create or redraw ONE slide wireframe PNG")
    sketch_mode = sketch.add_mutually_exclusive_group(required=True)
    sketch_mode.add_argument("--outline")
    sketch_mode.add_argument("--spec")
    sketch.add_argument("--topic", type=int)
    sketch.add_argument("--output", help="New editable layout JSON (requires --outline)")
    sketch.add_argument("--image", required=True, help="New PNG wireframe")
    content = commands.add_parser("content", help="Create source-grounded content selection template")
    content.add_argument("--sketch", required=True)
    content.add_argument("--output", required=True)
    preview = commands.add_parser("preview", help="Render chosen content for ONE slide as PNG")
    preview.add_argument("--content", required=True)
    preview.add_argument("--output", required=True)
    plan = commands.add_parser("plan", help="Legacy: create a reviewable JSON PPTX draft")
    plan.add_argument("--source", required=True)
    plan.add_argument("--output", required=True)
    render = commands.add_parser("render", help="Legacy: render a draft PPTX")
    choices = render.add_mutually_exclusive_group(required=True)
    choices.add_argument("--source")
    choices.add_argument("--plan")
    render.add_argument("--output", required=True)
    return parser


def main(argv=None):
    args = parser_for_cli().parse_args(argv)
    try:
        if args.command == "inspect":
            sections = read_story(args.source)
            print(json.dumps([{
                "title": s.title, "line": s.source_line, "images": len(s.images),
                "equations": len(s.equations), "evidence_urls": s.references,
            } for s in sections], ensure_ascii=False, indent=2))
        elif args.command == "outline":
            data = propose_outline(args.source, args.output)
            print("Major-topic candidates:")
            for i, item in enumerate(data["candidates"], 1):
                print(f"  {i}. {item['title']}")
            print(f"Review {args.output}; choose up to 4 topics and set approved=true.")
        elif args.command == "sketch":
            if args.outline:
                if args.topic is None or not args.output:
                    raise SlideToolError("--outline needs --topic and --output")
                create_sketch(args.outline, args.topic, args.output, args.image)
                print(f"Drafted ONE slide layout: {args.output} and {args.image}")
            else:
                if args.topic is not None or args.output:
                    raise SlideToolError("--spec only needs --image")
                draw_sketch(args.spec, args.image)
                print(f"Redrawn ONE slide wireframe: {args.image}")
        elif args.command == "content":
            create_copy(args.sketch, args.output)
            print(f"Fill ONE slide's content using the source excerpt: {args.output}")
        elif args.command == "preview":
            render_preview(args.content, args.output)
            print(f"Rendered ONE slide preview PNG: {args.output}")
        elif args.command == "plan":
            plan = create_plan(args.source, args.output)
            print(f"Drafted {len(plan['slides'])} legacy slides: {args.output}")
        else:
            count = render_plan(args.plan, args.output) if args.plan else render_story(
                args.source, args.output
            )
            print(f"Rendered {count} legacy draft PPTX slides: {args.output}")
        return 0
    except (SlideToolError, OSError, ValueError, KeyError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
