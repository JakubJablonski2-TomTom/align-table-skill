#!/usr/bin/env python3
"""Aligns the |=== tables of AsciiDoc files in place, one row per line.

Only table rows change; lines in listing blocks (----) stay as they are.
Run with --check to print the files that would change and exit 1.
"""
import re
import sys
import unicodedata

SPLIT = re.compile(r"(?<!\\)\|")


def width(text):
    return sum(0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in "WF" else 1
               for c in text)


def pad(text, size, fill=" "):
    return text + fill * (size - width(text))


def widths(rows):
    sizes = {}
    for row in rows:
        for i, cell in enumerate(row):
            sizes[i] = max(sizes.get(i, 0), width(cell))
    return sizes


def asciidoc_table(lines):
    rows = {n: [c.strip() for c in SPLIT.split(line)[1:]] for n, line in enumerate(lines)
            if line.startswith("|")}
    sizes = widths(rows.values())
    return ["| " + " | ".join(pad(c, sizes[i]) if i < len(rows[n]) - 1 else c
                              for i, c in enumerate(rows[n])) if n in rows else line
            for n, line in enumerate(lines)]


def align(text):
    lines = text.split("\n")
    out, i, listing = [], 0, False
    while i < len(lines):
        stripped = lines[i].strip()
        out.append(lines[i])
        i += 1
        if stripped == "----":
            listing = not listing
        elif not listing and stripped == "|===":
            block = []
            while i < len(lines) and lines[i].strip() != "|===":
                block.append(lines[i])
                i += 1
            out.extend(asciidoc_table(block))
    return "\n".join(out)


def main(args):
    check = "--check" in args
    changed = []
    for path in [a for a in args if a != "--check"]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        new = align(text)
        if new != text:
            changed.append(path)
            if not check:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
    for path in changed:
        print(("would align " if check else "aligned ") + path)
    return 1 if check and changed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
