#!/usr/bin/env python3
"""Run every Python exercise and fail if any of them fails. Used by CI."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.common import iter_exercises  # noqa: E402

TIMEOUT_S = 60


def main() -> int:
    files = [e for e in iter_exercises() if e.path.suffix == ".py"]
    failed = []
    for e in files:
        try:
            r = subprocess.run(
                [sys.executable, e.path.name],
                cwd=e.path.parent,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_S,
            )
            ok = r.returncode == 0
            err = r.stderr.strip().splitlines()[-1:] if not ok else []
        except subprocess.TimeoutExpired:
            ok, err = False, [f"timeout after {TIMEOUT_S}s"]
        print(f"{'PASS' if ok else 'FAIL'}  {e.rel}")
        if not ok:
            failed.append(e.rel)
            for line in err:
                print(f"      {line}")
    print(f"\n{len(files) - len(failed)}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
