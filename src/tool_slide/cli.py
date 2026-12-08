"""CLI for source review, explicit slide planning, and PPTX rendering."""
import argparse
import json
import sys
from .errors import SlideToolError
from .markdown_reader import read_story
from .plan import create_plan
from .presentation import render_plan, render_story


def parser_for_cli():
    parser = argparse.ArgumentParser(description="Markdown story to editable PPTX")
    commands = parser.add_subparsers(dest="command", required=True)
    inspect = commands.add_parser("inspect")
    inspect.add_argument("source")
    plan = commands.add_parser("plan", help="Create a reviewable JSON slide draft")
    plan.add_argument("--source", required=True)
    plan.add_argument("--output", required=True)
    render = commands.add_parser("render")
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
        elif args.command == "plan":
            plan = create_plan(args.source, args.output)
            print(f"Drafted {len(plan['slides'])} slides: {args.output}")
        else:
            count = render_plan(args.plan, args.output) if args.plan else render_story(
                args.source, args.output
            )
            print(f"Rendered {count} draft slides: {args.output}")
        return 0
    except (SlideToolError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
