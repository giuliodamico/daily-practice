# Daily Practice

One exercise a day in SQL, Python, pandas, statistics and machine learning. Each solution states the problem, the approach and its complexity, and every Python file carries its own tests, which CI runs on each push.

## Progress

<!-- STATS:START -->
| Metric | Value |
|---|---|
| Exercises solved | 3 |
| Active days | 3 |
| Current streak | 3 days |
| Longest streak | 3 days |
| Active days, last 30 | 3 / 30 |

| Category | Solved |
|---|---|
| sql | 1 |
| python | 0 |
| pandas | 1 |
| ml | 0 |
| stats | 0 |
| leetcode | 1 |
| aoc | 0 |
| notes | 0 |

**Latest**

- 2026-12-20 · `leetcode` · [Two Sum](leetcode/2026/12-20-two-sum.py)
- 2026-12-19 · `pandas` · [Recyclable and Low Fat Products](pandas/2026/12-19-recyclable-and-low-fat-products.py)
- 2026-12-18 · `sql` · [Second highest salary](sql/2026/12-18-second-highest-salary.sql)

_Updated 2026-12-20_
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
python3 next.py          # suggests the next exercise and copies the command
# paste the command: it creates the file, then solve the problem at the link
git add . && git commit -m "sql: Second Highest Salary" && git push
```

`next.py` draws from a curated catalog in `tools/catalog.py` (LeetCode SQL 50 in SQL and pandas, classic algorithm problems, statistics and ML from scratch), skips what is already solved and rotates categories. Options: `python3 next.py sql`, `-n 3` for three choices, `--random`, `--go` to create the file directly. `new.py` still works for anything outside the catalog.

A pre-commit hook refreshes the progress table above on every commit (`python tools/install_hook.py` to install it). `python tools/run_all.py` runs all Python solutions locally, the same check CI runs.
