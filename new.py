#!/usr/bin/env python3
"""Create today's exercise file from a template.

Usage:
    python new.py sql "Department top three salaries" --source https://leetcode.com/problems/department-top-three-salaries/
    python new.py pandas "Rolling 7-day average"
    python new.py aoc "Day 18" --date 2026-12-18
    python new.py --list

Use next.py to get a suggestion with the command ready to paste.
"""
from __future__ import annotations

import argparse
import datetime as dt
import shutil
import subprocess
import sys

from tools.common import CATEGORIES, ROOT, slugify

PY_TEMPLATE = '''"""
Title: {title}
Date: {date}
Category: {category}
Source: {source}
Difficulty: {difficulty}

Problem: {problem}

Approach:

Complexity: time O(?), space O(?)
"""


def solve():
    raise NotImplementedError


if __name__ == "__main__":
    # Tests: CI runs this file, so every assert here must pass.
    pass
'''

AOC_TEMPLATE = '''"""
Title: {title}
Date: {date}
Category: aoc
Source: {source}

Problem: {problem}

Approach:
"""
from pathlib import Path

EXAMPLE = """\\
"""


def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    # assert part1(EXAMPLE) == ...
    # Puzzle inputs stay local (*.input.txt is gitignored, as AoC asks).
    inp = Path(__file__).with_suffix(".input.txt")
    if inp.exists():
        data = inp.read_text()
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
'''

SQL_TEMPLATE = """-- Title: {title}
-- Date: {date}
-- Category: sql
-- Source: {source}
-- Difficulty: {difficulty}
--
-- Problem: {problem}
--
-- Approach:

"""

MD_TEMPLATE = """# Title: {title}

Date: {date}
Source: {source}

## What I learned

## Example

## Links
"""


def template_for(category: str) -> str:
    if category == "aoc":
        return AOC_TEMPLATE
    return {".py": PY_TEMPLATE, ".sql": SQL_TEMPLATE, ".md": MD_TEMPLATE}[CATEGORIES[category]]


def main() -> int:
    p = argparse.ArgumentParser(description="Create a new daily exercise file.")
    p.add_argument("category", nargs="?", choices=sorted(CATEGORIES))
    p.add_argument("title", nargs="?")
    p.add_argument("--source", default="", help="link to the problem")
    p.add_argument("--difficulty", default="", help="Easy / Medium / Hard")
    p.add_argument("--problem", default="", help="one-line problem statement")
    p.add_argument("--date", default=None, help="YYYY-MM-DD, default today")
    p.add_argument("--open", action="store_true", help="open the file in VS Code")
    p.add_argument("--list", action="store_true", help="list categories")
    args = p.parse_args()

    if args.list:
        for cat, ext in CATEGORIES.items():
            print(f"{cat:<10} {ext}")
        return 0
    if not args.category or not args.title:
        p.error("category and title are required")

    day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    ext = CATEGORIES[args.category]
    path = ROOT / args.category / f"{day:%Y}" / f"{day:%m-%d}-{slugify(args.title)}{ext}"
    if path.exists():
        print(f"Already exists: {path.relative_to(ROOT)}", file=sys.stderr)
        return 1

    path.parent.mkdir(parents=True, exist_ok=True)
    text = template_for(args.category).format(
        title=args.title,
        date=day.isoformat(),
        category=args.category,
        source=args.source,
        difficulty=args.difficulty,
        problem=args.problem,
    )
    path.write_text("\n".join(line.rstrip() for line in text.splitlines()) + "\n", encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    print(f"Created {rel}")
    print(f'When done: git add {rel} && git commit -m "{args.category}: {args.title}" && git push')

    if args.open:
        if shutil.which("code"):
            subprocess.run(["code", str(path)], check=False)
        else:
            print("Tip: in VS Code run 'Shell Command: Install code command in PATH' to enable --open")
    return 0


if __name__ == "__main__":
    sys.exit(main())
