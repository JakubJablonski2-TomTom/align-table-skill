---
name: align-tables
description: Aligns the tables of Markdown and AsciiDoc files vertically, in place, with a script instead of by hand. Use after writing or editing a .md or .adoc file that holds a table, or when asked to align or format tables.
---

# Align tables

Run the script for the format on every file you wrote or edited that holds a table:

```bash
python3 ~/.claude/skills/align-tables/align_markdown_tables.py <file.md>...
python3 ~/.claude/skills/align-tables/align_asciidoc_tables.py <file.adoc>...
```

They change only table lines:

- Markdown pipe tables: pads each cell to its column width and keeps the `:` alignment marks of the separator row.
- AsciiDoc `|===` tables, one row per line: pads each cell except the last of a row, across the whole block.
- Lines in fenced code blocks (```` ``` ````, `~~~`) and AsciiDoc listing blocks (`----`) stay as they are.
- Widths count wide characters such as CJK as 2 and combining marks as 0.

`--check` changes nothing: each script prints the files that would change and exits with 1.

Do not align tables by hand, and do not read the file back to check the result: each script prints `aligned <file>` for each file it changed.

AsciiDoc cells that span lines, or a row whose cells start with a span such as `2+|`, are not aligned; align those by hand if needed.

The self-check of both scripts is `python3 ~/.claude/skills/align-tables/test_align_tables.py`.
