#!/usr/bin/env python3
"""Count characters before/after, honestly. Local only, standard library only.

Usage:
    python3 count_chars.py 'before text' 'after text'
    python3 count_chars.py --before 'before text' --after 'after text'
    python3 count_chars.py --before-file a.txt --after-file b.txt
    python3 count_chars.py --before-file - --after 'after text'   # - reads stdin

Each side takes exactly one source: positional text, --before/--after,
or --before-file/--after-file. Mixing sources for one side is an error.
A trailing newline in a file/stdin is not counted (use --keep-newline).
Character count = Python len(text). If a side is missing entirely,
prints "not measured". A named file that cannot be read is an error
(message on stderr, exit 2), never a silent "not measured".
Never invents a percentage: one is printed only when both sides counted.
No network, no API key, no server.
"""

import argparse
import sys


def read_side(label, positional, named, path, keep_newline):
    sources = [s for s in (positional, named, path) if s is not None]
    if len(sources) > 1:
        print(f"error: {label}: give only one source (text or file)", file=sys.stderr)
        raise SystemExit(2)
    if positional is not None:
        return positional
    if named is not None:
        return named
    if path is not None:
        try:
            if path == "-":
                text = sys.stdin.read()
            else:
                with open(path, encoding="utf-8") as f:
                    text = f.read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"error: {label}: cannot read {path}: {e}", file=sys.stderr)
            raise SystemExit(2)
        if not keep_newline:
            text = text.rstrip("\r\n")
        return text
    return None


def main():
    p = argparse.ArgumentParser(description="Honest before/after character counter.")
    p.add_argument("before_pos", nargs="?", help="before text")
    p.add_argument("after_pos", nargs="?", help="after text")
    p.add_argument("--before", help="before text (named)")
    p.add_argument("--after", help="after text (named)")
    p.add_argument("--before-file", help="file with before text (- for stdin)")
    p.add_argument("--after-file", help="file with after text (- for stdin)")
    p.add_argument("--keep-newline", action="store_true",
                   help="count a file's trailing newline too")
    args = p.parse_args()

    before = read_side("before", args.before_pos, args.before, args.before_file, args.keep_newline)
    after = read_side("after", args.after_pos, args.after, args.after_file, args.keep_newline)

    if before is None or after is None:
        print("not measured")
        return 0

    b, a = len(before), len(after)
    print(f"before: {b} characters")
    print(f"after: {a} characters")
    if b > 0:
        saved = b - a
        print(f"difference: {saved} characters ({saved * 100 / b:.1f}% of before)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
