#!/usr/bin/env python3
"""Suggest the next exercise and print the command that creates it.

    python3 next.py            # next exercise, balanced across categories
    python3 next.py sql        # next exercise in one category
    python3 next.py -n 3       # three options to choose from
    python3 next.py --random   # random pick instead of the catalog order
    python3 next.py --go       # create the file right away

On macOS the command is also copied to the clipboard: paste it and press Enter.
"""
from __future__ import annotations

import argparse
import random
import shlex
import shutil
import subprocess
import sys
from collections import Counter

from tools.catalog import CATALOG, WEIGHTS, Problem
from tools.common import iter_exercises, normalize_url, slugify


def done_keys() -> set[tuple[str, str]]:
    keys = set()
    for e in iter_exercises():
        keys.add((e.category, e.slug))
        if e.source:
            keys.add((e.category, normalize_url(e.source)))
    return keys


def is_done(p: Problem, keys: set[tuple[str, str]]) -> bool:
    if (p.category, slugify(p.title)) in keys:
        return True
    return bool(p.url) and (p.category, normalize_url(p.url)) in keys


def command(p: Problem) -> list[str]:
    cmd = ["python3", "new.py", p.category, p.title]
    if p.url:
        cmd += ["--source", p.url]
    if p.difficulty:
        cmd += ["--difficulty", p.difficulty]
    if p.problem:
        cmd += ["--problem", p.problem]
    return cmd + ["--open"]


def copy_to_clipboard(text: str) -> bool:
    for tool in (["pbcopy"], ["wl-copy"], ["xclip", "-selection", "clipboard"]):
        if shutil.which(tool[0]):
            try:
                subprocess.run(tool, input=text, text=True, check=True)
                return True
            except (OSError, subprocess.CalledProcessError):
                return False
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description="Suggest the next daily exercise.")
    ap.add_argument("category", nargs="?", choices=sorted(WEIGHTS))
    ap.add_argument("-n", type=int, default=1, help="number of suggestions")
    ap.add_argument("--random", action="store_true", help="random pick")
    ap.add_argument("--go", action="store_true", help="create the first suggestion now")
    args = ap.parse_args()

    keys = done_keys()
    todo = [p for p in CATALOG if not is_done(p, keys)]
    total = Counter(p.category for p in CATALOG)
    left = Counter(p.category for p in todo)
    solved = {c: total[c] - left[c] for c in WEIGHTS}

    if args.category:
        pool = [p for p in todo if p.category == args.category]
        if args.random:
            random.shuffle(pool)
        picks = pool[: args.n]
    else:
        # least-practiced category relative to its weight comes first
        cats = sorted((c for c in WEIGHTS if left[c]), key=lambda c: (solved[c] / WEIGHTS[c], -WEIGHTS[c]))
        if args.random:
            cats = random.sample(cats, len(cats))
        picks = []
        for c in cats[: args.n]:
            pool = [p for p in todo if p.category == c]
            picks.append(random.choice(pool) if args.random else pool[0])

    if not picks:
        print("Catalog complete for this selection. Add new entries in tools/catalog.py.")
        return 0

    for i, p in enumerate(picks, 1):
        label = f" ({p.difficulty})" if p.difficulty else ""
        prefix = f"{i}. " if len(picks) > 1 else "Next: "
        print(f"{prefix}[{p.category}] {p.title}{label}")
        if p.url:
            print(f"   {p.url}")
        elif p.problem:
            print(f"   {p.problem}")
        print(f"\n   {shlex.join(command(p))}\n")

    first = shlex.join(command(picks[0]))
    if args.go:
        result = subprocess.run([sys.executable, *command(picks[0])[1:]])
        if result.returncode == 0 and picks[0].url:
            print(f"Open the problem: {picks[0].url}")
        return result.returncode
    if copy_to_clipboard(first):
        which = "Option 1 copied" if len(picks) > 1 else "Command copied"
        print(f"{which} to the clipboard: paste it in the terminal and press Enter.")

    print("Progress: " + " · ".join(f"{c} {solved[c]}/{total[c]}" for c in WEIGHTS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
