#!/usr/bin/env python3
"""Fail if a content page has a ## section with no link, or no Last checked line.

Sections exempt from the link rule: In plain English, When you'd use it, Changelog,
and root files, README maps, ops/ and interesting/ (Tyler's own words).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXEMPT_SECTIONS = {"in plain english", "when you'd use it", "changelog"}
EXEMPT_DIRS = {"ops", "interesting", ".github", "scripts"}
LINK = re.compile(r"\]\(https?://")


def check(path: pathlib.Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8")
    if "Last checked:" not in text and "Last verified:" not in text:
        errors.append(f"{path}: missing 'Last checked:' line")
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    for section in sections:
        title, _, body = section.partition("\n")
        if title.strip().lower() in EXEMPT_SECTIONS:
            continue
        if not LINK.search(body):
            errors.append(f"{path}: section '{title.strip()}' has no source link")
    return errors


def main() -> int:
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        # Root files (README, CLAUDE, sources) are config, region READMEs are maps.
        if len(rel.parts) == 1 or rel.parts[0] in EXEMPT_DIRS or path.name == "README.md":
            continue
        errors.extend(check(path))
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
