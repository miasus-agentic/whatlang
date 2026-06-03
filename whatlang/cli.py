#!/usr/bin/env python3
"""whatlang CLI - Detect the natural language of text input."""

import argparse
import json
import sys

from whatlang import __version__
from whatlang.detector import detect, detect_batch


COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "green": "\033[32m",
    "cyan": "\033[36m",
    "yellow": "\033[33m",
}


def _c(text: str, color: str) -> str:
    """Colorize text for terminal output."""
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"


def _bar(value: float, width: int = 20, color: bool = True) -> str:
    """Create a text progress bar."""
    filled = int(value * width)
    empty = width - filled
    if color:
        return f"[{_c('█' * filled, 'green')}{_c('░' * empty, 'dim')}]"
    return f"[{'█' * filled}{'░' * empty}]"


def _format_result(result: dict, text: str = "", color: bool = True) -> str:
    """Format a detection result for display."""
    lang = result["language"]
    conf = result["confidence"]
    method = result["method"]

    if color:
        lang_s = _c(lang, "green")
        conf_s = _c(f"{conf:.0%}", "cyan" if conf > 0.6 else "yellow")
        method_s = _c(f"({method})", "dim")
        label_t = _c("Text:", "dim")
        label_l = _c("Language:", "dim")
        label_c = _c("Confidence:", "dim")
    else:
        lang_s = lang
        conf_s = f"{conf:.0%}"
        method_s = f"({method})"
        label_t = "Text:"
        label_l = "Language:"
        label_c = "Confidence:"

    lines = []
    if text:
        preview = text[:60] + ("..." if len(text) > 60 else "")
        lines.append(f"  {label_t} {preview}")
    lines.append(f"  {label_l} {lang_s}")
    lines.append(f"  {label_c} {conf_s} {_bar(conf, 20, color)} {method_s}")
    return "\n".join(lines)


def cmd_detect(args):
    """Detect language from text argument or stdin."""
    texts = []

    if args.text:
        texts.append(" ".join(args.text))
    elif not sys.stdin.isatty():
        for line in sys.stdin:
            line = line.strip()
            if line:
                texts.append(line)
    else:
        print("Error: Provide text as argument or pipe from stdin.", file=sys.stderr)
        print('  whatlang detect "Hello world"', file=sys.stderr)
        print('  echo "Bonjour" | whatlang detect', file=sys.stderr)
        sys.exit(1)

    color = sys.stdout.isatty() and not args.json

    if args.json:
        results = detect_batch(texts)
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
    else:
        header = _c("whatlang", "bold") if color else "whatlang"
        print(f"\n{header}\n")
        for text in texts:
            result = detect(text)
            print(_format_result(result, text, color))
            print()


def cmd_batch(args):
    """Detect language from a file."""
    try:
        with open(args.file, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    color = sys.stdout.isatty() and not args.json

    if args.json:
        results = [{"text": line, **detect(line)} for line in lines]
        print(json.dumps(results, indent=2))
    else:
        label = _c("whatlang batch", "bold") if color else "whatlang batch"
        print(f"\n{label}")
        info = _c(f"Processing {len(lines)} lines...", "dim") if color else f"Processing {len(lines)} lines..."
        print(f"  {info}\n")
        for line in lines:
            result = detect(line)
            lang = result["language"]
            conf = result["confidence"]
            preview = line[:50] + ("..." if len(line) > 50 else "")
            if color:
                print(f"  {_c(lang, 'green')} ({_c(f'{conf:.0%}', 'cyan')}) <- {preview}")
            else:
                print(f"  {lang} ({conf:.0%}) <- {preview}")


def main():
    parser = argparse.ArgumentParser(
        prog="whatlang",
        description="Detect the natural language of any text input.",
        epilog=(
            'Examples:\n'
            '  whatlang detect "Hello, how are you?"\n'
            '  whatlang detect "Bonjour le monde"\n'
            '  echo "Guten Tag" | whatlang detect\n'
            '  whatlang batch input.txt --json'
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"whatlang {__version__}")

    sub = parser.add_subparsers(dest="command")

    p1 = sub.add_parser("detect", help="Detect language of text")
    p1.add_argument("text", nargs="*", help="Text to analyze")
    p1.add_argument("--json", action="store_true", help="Output as JSON")
    p1.set_defaults(func=cmd_detect)

    p2 = sub.add_parser("batch", help="Detect language from a file")
    p2.add_argument("file", help="Input file path")
    p2.add_argument("--json", action="store_true", help="Output as JSON")
    p2.set_defaults(func=cmd_batch)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    args.func(args)


if __name__ == "__main__":
    main()
