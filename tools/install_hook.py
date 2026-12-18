#!/usr/bin/env python3
"""Install a git pre-commit hook that refreshes the README stats on every commit."""
from __future__ import annotations

import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = """#!/bin/sh
python3 tools/stats.py --quiet || exit 1
git add README.md
"""


def main() -> int:
    hooks = ROOT / ".git" / "hooks"
    if not hooks.is_dir():
        print("Run `git init` first.", file=sys.stderr)
        return 1
    hook = hooks / "pre-commit"
    hook.write_text(HOOK, encoding="utf-8")
    hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(f"Installed {hook.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
