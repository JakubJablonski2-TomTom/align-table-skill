#!/usr/bin/env python3
"""Self-check of both scripts: python3 test_align_tables.py"""
import align_asciidoc_tables
import align_markdown_tables

md = "x | y\n\n| Unit | Meaning |\n|:--|--:|\n| µs | a \\| b |\n| 日本 | wide |\n\n```\n| a | b |\n|-|-|\n```"
expected_md = ("x | y\n\n| Unit | Meaning |\n| :--- | ------: |\n| µs   | a \\| b  |\n| 日本 | wide    |\n\n"
               "```\n| a | b |\n|-|-|\n```")
assert align_markdown_tables.align(md) == expected_md, align_markdown_tables.align(md)
assert align_markdown_tables.align(expected_md) == expected_md

adoc = "|===\n| Unit | Meaning\n\n| ms | milliseconds\n|===\n----\n| a | b\n----"
expected_adoc = "|===\n| Unit | Meaning\n\n| ms   | milliseconds\n|===\n----\n| a | b\n----"
assert align_asciidoc_tables.align(adoc) == expected_adoc, align_asciidoc_tables.align(adoc)
assert align_asciidoc_tables.align(expected_adoc) == expected_adoc
print("ok")
