#!/usr/bin/env python3
"""Rebuild the stats block in README.md from the exercise files."""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.common import CATEGORIES, ROOT, iter_exercises  # noqa: E402

START = "<!-- STATS:START -->"
END = "<!-- STATS:END -->"
RECENT = 10


def streaks(days: set[dt.date], today: dt.date) -> tuple[int, int]:
    if not days:
        return 0, 0
    ordered = sorted(days)
    longest = run = 1
    for a, b in zip(ordered, ordered[1:]):
        run = run + 1 if (b - a).days == 1 else 1
        longest = max(longest, run)
    # the current streak survives until the end of today
    d = today if today in days else today - dt.timedelta(days=1)
    current = 0
    while d in days:
        current += 1
        d -= dt.timedelta(days=1)
    return current, longest


def plural(n: int, word: str) -> str:
    return f"{n} {word}" + ("" if n == 1 else "s")


def build_block(today: dt.date) -> str:
    exercises = list(iter_exercises())
    days = {e.date for e in exercises}
    current, longest = streaks(days, today)
    last30 = sum(1 for d in days if 0 <= (today - d).days < 30)
    counts = Counter(e.category for e in exercises)

    lines = [
        START,
        "| Metric | Value |",
        "|---|---|",
        f"| Exercises solved | {len(exercises)} |",
        f"| Active days | {len(days)} |",
        f"| Current streak | {plural(current, 'day')} |",
        f"| Longest streak | {plural(longest, 'day')} |",
        f"| Active days, last 30 | {last30} / 30 |",
        "",
        "| Category | Solved |",
        "|---|---|",
    ]
    lines += [f"| {cat} | {counts.get(cat, 0)} |" for cat in CATEGORIES]

    recent = sorted(exercises, key=lambda e: (e.date, e.rel), reverse=True)[:RECENT]
    if recent:
        lines += ["", "**Latest**", ""]
        lines += [f"- {e.date} · `{e.category}` · [{e.title}]({e.rel})" for e in recent]
    lines += ["", f"_Updated {today.isoformat()}_", END]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--quiet", action="store_true")
    p.add_argument("--today", default=None, help="YYYY-MM-DD, for testing")
    args = p.parse_args()

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("README.md is missing the STATS markers", file=sys.stderr)
        return 1
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = head + build_block(today) + tail
    if new != text:
        readme.write_text(new, encoding="utf-8")
    if not args.quiet:
        print("README stats updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
