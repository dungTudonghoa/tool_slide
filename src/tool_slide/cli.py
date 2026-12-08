import argparse
import json
import sys
from pptx import Presentation
from .docx_reader import extract_fields
from .template import placeholders, fill_template
from .errors import SlideToolError

def main(argv=None):
    parser = argparse.ArgumentParser(description="Fill existing PPTX from DOCX")
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("inspect")
    scan.add_argument("template")
    fill = commands.add_parser("fill")
    for arg in ["docx", "template", "output"]:
        fill.add_argument("--" + arg, required=True)
    fill.add_argument("--allow-unused", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect":
            print(json.dumps({"placeholders": sorted(placeholders(Presentation(args.template)))}))
        else:
            fields = extract_fields(args.docx)
            count = fill_template(args.template, fields, args.output, not args.allow_unused)
            print(f"Filled {count} markers into {args.output}")
        return 0
    except (SlideToolError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
