# align-table-skill

A Claude Code skill, `align-tables`, that aligns the tables of Markdown and AsciiDoc files vertically with a script, instead of by hand.

| File                                    | What it does                                    |
| --------------------------------------- | ----------------------------------------------- |
| `align-tables/SKILL.md`                 | The skill: when and how Claude runs the scripts |
| `align-tables/align_markdown_tables.py` | Aligns Markdown pipe tables in place            |
| `align-tables/align_asciidoc_tables.py` | Aligns AsciiDoc `\|===` tables in place         |
| `align-tables/test_align_tables.py`     | Self-check of both scripts                      |

The scripts need only Python 3.

To install the skill, link it into your personal skills:

```bash
ln -s "$PWD/align-tables" ~/.claude/skills/align-tables
```

Run the self-check:

```bash
python3 align-tables/test_align_tables.py
```
