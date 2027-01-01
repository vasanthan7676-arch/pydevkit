"""Command-line interface for PyDevKit.

Examples:
    python -m pydevkit text "Hello world. Hello Python!"
    python -m pydevkit json-format '{"a": 1}' --sort-keys
    python -m pydevkit json-validate data.json --file
    python -m pydevkit password --length 20
    python -m pydevkit organize ~/Downloads --dry-run
    python -m pydevkit duplicates ~/Documents
    python -m pydevkit logs app.log
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .duplicates import find_duplicates
from .file_organizer import organize_files
from .json_tools import format_json, validate_json
from .log_analyzer import analyze_log
from .passwords import generate_password
from .text_analyzer import analyze_text


def _read_input(value: str, from_file: bool) -> str:
    return Path(value).read_text(encoding="utf-8") if from_file else value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pydevkit", description="PyDevKit — Python Developer Toolkit"
    )
    parser.add_argument("--version", action="version", version=f"pydevkit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_text = sub.add_parser("text", help="Analyze text (words, sentences, common words)")
    p_text.add_argument("input", help="Text to analyze, or a file path with --file")
    p_text.add_argument("--file", action="store_true", help="Treat input as a file path")
    p_text.add_argument("--top", type=int, default=5, help="How many common words to show")

    p_fmt = sub.add_parser("json-format", help="Pretty-print JSON")
    p_fmt.add_argument("input", help="JSON string, or a file path with --file")
    p_fmt.add_argument("--file", action="store_true", help="Treat input as a file path")
    p_fmt.add_argument("--indent", type=int, default=2)
    p_fmt.add_argument("--sort-keys", action="store_true")

    p_val = sub.add_parser("json-validate", help="Check whether JSON is valid")
    p_val.add_argument("input", help="JSON string, or a file path with --file")
    p_val.add_argument("--file", action="store_true", help="Treat input as a file path")

    p_pw = sub.add_parser("password", help="Generate a secure password")
    p_pw.add_argument("--length", type=int, default=16)
    p_pw.add_argument("--no-uppercase", action="store_true")
    p_pw.add_argument("--no-digits", action="store_true")
    p_pw.add_argument("--no-symbols", action="store_true")

    p_org = sub.add_parser("organize", help="Sort files into category folders")
    p_org.add_argument("directory")
    p_org.add_argument("--dry-run", action="store_true", help="Show moves without moving")

    p_dup = sub.add_parser("duplicates", help="Find duplicate files by content")
    p_dup.add_argument("directory")
    p_dup.add_argument("--no-recursive", action="store_true")

    p_log = sub.add_parser("logs", help="Summarize a log file by level")
    p_log.add_argument("file")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        if args.command == "text":
            result = analyze_text(_read_input(args.input, args.file), top_words=args.top)
            print(json.dumps(result, indent=2))
        elif args.command == "json-format":
            print(
                format_json(
                    _read_input(args.input, args.file),
                    indent=args.indent,
                    sort_keys=args.sort_keys,
                )
            )
        elif args.command == "json-validate":
            result = validate_json(_read_input(args.input, args.file))
            if result["valid"]:
                print("Valid JSON")
            else:
                print(f"Invalid JSON: {result['error']}")
                return 1
        elif args.command == "password":
            print(
                generate_password(
                    length=args.length,
                    use_uppercase=not args.no_uppercase,
                    use_digits=not args.no_digits,
                    use_symbols=not args.no_symbols,
                )
            )
        elif args.command == "organize":
            moves = organize_files(args.directory, dry_run=args.dry_run)
            verb = "Would move" if args.dry_run else "Moved"
            for move in moves:
                print(f"{verb}: {move['source']} -> {move['destination']}")
            print(f"{len(moves)} file(s) {'to organize' if args.dry_run else 'organized'}")
        elif args.command == "duplicates":
            groups = find_duplicates(args.directory, recursive=not args.no_recursive)
            if not groups:
                print("No duplicates found")
            for digest, paths in groups.items():
                print(f"\n{digest[:12]}… ({len(paths)} copies)")
                for path in paths:
                    print(f"  {path}")
        elif args.command == "logs":
            result = analyze_log(args.file)
            print(f"Total lines: {result['total_lines']}")
            for level, count in sorted(result["level_counts"].items()):
                print(f"  {level}: {count}")
            if result["most_common_errors"]:
                print("Most common errors:")
                for message, count in result["most_common_errors"]:
                    print(f"  [{count}x] {message}")
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
