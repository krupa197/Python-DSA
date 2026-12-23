# Python-DSA

Learn Python for Data Structures & Algorithms, from beginner to advanced,
with runnable lessons, 205 auto-graded exercises, and visual dry runs.

**New here? Read [START_HERE.md](START_HERE.md).**

## What's inside

| Folder | Contents |
|---|---|
| [`python_dsa_basics/`](python_dsa_basics/) | 9 Python lessons for DSA + 12 graded exercises |
| [`python_notes/`](python_notes/index.html) | Python syntax notes for DSA (searchable web page, open `index.html` in a browser) |
| [`dsa/`](dsa/) | 16 topics (Basic, Intermediate, Advanced): `lesson.py`, `exercises.py`, `solutions.py` |
| [`dsa/00_problem_solving/`](dsa/00_problem_solving/lesson.md) | The 7-step problem-solving method |
| [`dsa_visualizer/`](dsa_visualizer/) | Browser dry runs: `index.html` (8 animated classics), `dry_run.html` (every exercise) |

Topics: arrays, strings, hash tables, linked lists, stacks, queues, binary trees,
BSTs, heaps, graphs, tries, union-find, segment trees, Fenwick trees, LRU/LFU cache
design, sparse tables and binary lifting.

## Quick start

Requirements: **Python 3.9+** only (standard library, nothing to install).

```
git clone https://github.com/krupa197/Python-DSA.git
cd Python-DSA
python run_all_checks.py                 # optional: should print ALL CHECKS PASSED
cd python_dsa_basics
python 01_variables_and_types.py
```

On Windows you can use `py` instead of `python`; on macOS/Linux use `python3`.

## How the exercises work

Each `exercises.py` has problems marked WARM-UP, CORE and CHALLENGE, with hints.
Replace `raise NotImplementedError` with your code and run the file: each problem
shows `[PASS]`, `[FAIL]` or `[TODO]`. Compare with `solutions.py` afterwards.

## Dry runs

- Open `dsa_visualizer/dry_run.html` in a browser to step through any solution line by line.
- To dry-run your own answers: `python dsa_visualizer/trace_all.py --mine`, then reload the page.
- In VS Code, press **F5** on any file to step through it with the debugger.