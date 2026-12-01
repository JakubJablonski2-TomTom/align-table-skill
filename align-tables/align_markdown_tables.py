#!/usr/bin/env python3
"""Aligns the pipe tables of Markdown files in place.

Only table lines change; lines in fenced code blocks (``` or ~~~) stay as they are.
Run with --check to print the files that would change and exit 1.
"""
import re
import sys
import unicodedata

SPLIT = re.compile(r"(?<!\\)\|")
SEPARATOR = re.compile(r"^:?-+:?$")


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


def markdown_table(lines):
    rows = [[c.strip() for c in SPLIT.split(line.strip().strip("|"))] for line in lines]
    is_sep = [all(SEPARATOR.match(c) for c in row) for row in rows]
    sizes = widths([r for r, s in zip(rows, is_sep) if not s])
    out = []
    for row, sep in zip(rows, is_sep):
        cells = []
        for i, cell in enumerate(row):
            size = max(sizes.get(i, 0), 3)
            if sep:
                left, right = cell.startswith(":"), cell.endswith(":")
                cells.append((":" if left else "-") + "-" * (size - 2) + (":" if right else "-"))
            else:
                cells.append(pad(cell, size))
        indent = lines[0][: len(lines[0]) - len(lines[0].lstrip())]
        out.append(indent + "| " + " | ".join(cells) + " |")
    return out


def align(text):
    lines = text.split("\n")
    out, i, fence = [], 0, None
    while i < len(lines):
        stripped = lines[i].strip()
        marker = stripped[:3] if stripped[:3] in ("```", "~~~") else None
        if marker and (fence is None or marker == fence):
            fence = None if fence else marker
        elif not fence and stripped.startswith("|"):
            k = i
            while k < len(lines) and lines[k].strip().startswith("|"):
                k += 1
            out.extend(markdown_table(lines[i:k]) if k - i >= 2 else lines[i:k])
            i = k
            continue
        out.append(lines[i])
        i += 1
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
