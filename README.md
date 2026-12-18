# Daily Practice

One exercise a day in SQL, Python, pandas, statistics and machine learning. Each solution states the problem, the approach and its complexity, and every Python file carries its own tests, which CI runs on each push.

## Progress

<!-- STATS:START -->
| Metric | Value |
|---|---|
| Exercises solved | 0 |
| Active days | 0 |
| Current streak | 0 days |
| Longest streak | 0 days |
| Active days, last 30 | 0 / 30 |

| Category | Solved |
|---|---|
| sql | 0 |
| python | 0 |
| pandas | 0 |
| ml | 0 |
| stats | 0 |
| leetcode | 0 |
| aoc | 0 |
| notes | 0 |

_Updated 2026-12-18_
<!-- STATS:END -->

## Structure

```
<category>/<year>/<MM-DD>-<slug>.<ext>
```

| Folder | Content |
|---|---|
| `sql/` | SQL problems (LeetCode, StrataScratch, DataLemur) |
| `python/` | Core Python and algorithms |
| `pandas/` | Data wrangling and analysis |
| `stats/` | Probability and statistics, implemented from scratch |
| `ml/` | ML concepts implemented from scratch with numpy |
| `leetcode/` | Algorithm problems |
| `aoc/` | Advent of Code (inputs not published) |
| `notes/` | Short write-ups of things learned |

## Workflow

```bash
python new.py sql "Department top three salaries" --source <link>
# solve it, add asserts for Python files
git add . && git commit -m "sql: Department top three salaries" && git push
```

A pre-commit hook refreshes the progress table above on every commit (`python tools/install_hook.py` to install it). `python tools/run_all.py` runs all Python solutions locally, the same check CI runs.
