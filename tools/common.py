"""Shared helpers: categories, file naming and exercise discovery."""
from __future__ import annotations

import datetime as dt
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# category -> file extension
CATEGORIES: dict[str, str] = {
    "sql": ".sql",
    "python": ".py",
    "pandas": ".py",
    "ml": ".py",
    "stats": ".py",
    "leetcode": ".py",
    "aoc": ".py",
    "notes": ".md",
}

# files live at <category>/<YYYY>/<MM>-<DD>-<slug>.<ext>
STEM_RE = re.compile(r"^(\d{2})-(\d{2})-[a-z0-9-]+$")
TITLE_RE = re.compile(r"^\s*(?:--|#)?\s*Title:\s*(.+?)\s*$")
SOURCE_RE = re.compile(r"^\s*(?:--|#)?\s*Source:\s*(\S+)\s*$")


def normalize_url(url: str) -> str:
    url = url.strip().lower().split("?")[0].split("#")[0]
    url = re.sub(r"^https?://(www\.)?", "", url)
    url = re.sub(r"/description$", "", url.rstrip("/"))
    return url.rstrip("/")


@dataclass(frozen=True)
class Exercise:
    category: str
    date: dt.date
    path: Path

    @property
    def title(self) -> str:
        try:
            with self.path.open(encoding="utf-8") as fh:
                for _, line in zip(range(8), fh):
                    m = TITLE_RE.match(line)
                    if m:
                        return m.group(1)
        except OSError:
            pass
        return self.path.stem[6:].replace("-", " ")

    @property
    def source(self) -> str:
        try:
            with self.path.open(encoding="utf-8") as fh:
                for _, line in zip(range(12), fh):
                    m = SOURCE_RE.match(line)
                    if m:
                        return m.group(1)
        except OSError:
            pass
        return ""

    @property
    def slug(self) -> str:
        return self.path.stem[6:]

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:60].rstrip("-") or "exercise"


def iter_exercises():
    for cat, ext in CATEGORIES.items():
        base = ROOT / cat
        if not base.is_dir():
            continue
        for year_dir in sorted(base.iterdir()):
            if not (year_dir.is_dir() and re.fullmatch(r"\d{4}", year_dir.name)):
                continue
            for f in sorted(year_dir.iterdir()):
                if not f.is_file() or f.suffix != ext:
                    continue
                m = STEM_RE.match(f.stem)
                if not m:
                    continue
                try:
                    day = dt.date(int(year_dir.name), int(m[1]), int(m[2]))
                except ValueError:
                    continue
                yield Exercise(cat, day, f)
