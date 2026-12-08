"""CLI entry point for Markdown narrative processing."""
import argparse
import json
import sys
from .errors import SlideToolError
from .markdown_reader import read_story
from .presentation import render_story


def main(argv=None):
    parser = argparse.ArgumentParser(description='Markdown story to editable PPTX MVP')
    commands = parser.add_subparsers(dest='command', required=True)
    inspect = commands.add_parser('inspect')
    inspect.add_argument('source')
    render = commands.add_parser('render')
    render.add_argument('--source', required=True)
    render.add_argument('--output', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'inspect':
            sections = read_story(args.source)
            print(json.dumps([{'title': s.title, 'line': s.source_line,
                'images': len(s.images), 'equations': len(s.equations)}
                for s in sections], ensure_ascii=False, indent=2))
        else:
            count = render_story(args.source, args.output)
            print(f'Rendered {count} draft slides to {args.output}')
        return 0
    except (SlideToolError, OSError, ValueError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
