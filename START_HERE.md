# START HERE - Your Path from Python Beginner to DSA

This repository contains two courses, a syntax notes page, and two visual dry-run tools:

| Folder | What it is |
|---|---|
| `python_dsa_basics/` | The Python you need for DSA. Do this first (about 1-2 weeks). |
| `python_notes/index.html` | Searchable Python syntax notes for DSA (cheat sheet). Keep it open while you code. |
| `dsa/` | 16 data-structure topics, Basic to Advanced: lessons, 205 graded exercises, solutions. |
| `dsa_visualizer/index.html` | Animated dry runs of 8 classic algorithms, with plain-English explanations. |
| `dsa_visualizer/dry_run.html` | Line-by-line dry run of EVERY exercise (official solutions or your own code). |

---

## Step 0 - Setup (once)

**Requirements:** Python 3.9 or newer. That is all: the course uses only the Python
standard library, so there is nothing to `pip install`. VS Code with the
**Python** extension (by Microsoft) is recommended but optional.

1. Install Python from https://www.python.org/downloads/
   (Windows: tick **"Add python.exe to PATH"** in the installer).
2. Check it works in a terminal:
   - Windows: `py --version` or `python --version`
   - macOS / Linux: `python3 --version`
3. Get the code:
   ```
   git clone https://github.com/krupa197/Python-DSA.git
   cd Python-DSA
   ```
4. Optional: check everything works (about 30 seconds):
   ```
   python run_all_checks.py
   ```
   It should end with `ALL CHECKS PASSED`.

> In the commands below, write `python`. On Windows you can use `py` instead;
> on macOS/Linux use `python3`.
> Windows tip: if `python` opens the Microsoft Store, open **Settings -> Apps ->
> Advanced app settings -> App execution aliases** and turn off the two Python entries.

---

## Step 1 - Run your first lesson

**Easiest (VS Code):** open this folder in VS Code, open
`python_dsa_basics/01_variables_and_types.py`, and click the **Run button (triangle)**
in the top-right corner. The first time, VS Code may ask you to pick a Python
interpreter: choose the one you installed (or press `Ctrl+Shift+P` ->
"Python: Select Interpreter").

**Terminal:**
```
cd python_dsa_basics
python 01_variables_and_types.py
```

Then:
1. Read the file **top to bottom next to its output**. Every printed line matches the code.
2. **Change something and run again.** Predict the output *before* you run.
3. Do the **TRY IT** tasks at the bottom of each file.
4. Continue with `02_...` up to `09_...`, then solve `exercises.py`.
5. Keep `python_notes/index.html` open in a browser as a quick reference
   (search box at the top, copy button on every example).

### Suggested pace for the Python course
| Day | Lesson |
|-----|--------|
| 1 | 01 Variables and types |
| 2 | 02 Control flow |
| 3-4 | 03 Functions and recursion (recursion takes time, that is normal) |
| 5 | 04 Lists and strings |
| 6 | 05 Dicts, sets, tuples |
| 7 | 06 Built-in tools (deque, Counter, heapq, bisect) |
| 8 | 07 Classes for DSA |
| 9 | 08 Big-O complexity |
| 10 | 09 Idioms and pitfalls |
| 11-12 | `exercises.py` - all 12 problems |

---

## Step 2 - See the logic with a DRY RUN

### A) Animated dry run of 8 classic algorithms
Open `dsa_visualizer/index.html` in any browser (double-click it; no install, works offline).
Pick an algorithm (reverse, two sum, sliding window, binary search, Kadane,
valid brackets, next greater, BFS on a grid) and press **Next** or the right arrow key.
You see the highlighted code line, the array/stack/grid with pointers, a
plain-English explanation of each step, and the variables. You can type your own input.

### B) Dry run of EVERY exercise (all 205)
Open `dsa_visualizer/dry_run.html`.
- The left menu lists every exercise, grouped by topic, with a search box.
- **Official solutions** mode steps through the model answer on a test input:
  highlighted line, changed variables, all variables, and the call stack.
- **My code** mode does the same for YOUR code in `exercises.py`. After you change
  an answer, rebuild the dry runs and reload the page:
  ```
  python dsa_visualizer/trace_all.py --mine
  ```
  Badges show `pass`, `fail`, `error`, or `todo` (not written yet).
- If you edit a `solutions.py`, rebuild the official data with
  `python dsa_visualizer/trace_all.py`.
- A few very long runs show only their first 300 steps (badge `truncated`).

### C) Step through any file in VS Code (debugger)
Open any lesson or exercise file and press **F5** ("Dry run current file").
Then **F10** = next line, **F11** = step into a function, **Shift+F11** = step out.
Watch the **Variables** panel. This is the fastest way to see why an exercise shows `[FAIL]`.

### D) Dry run on paper (the interview skill)
Make a table with one column per variable and one row per loop step.
`dsa/00_problem_solving/lesson.md` shows a full example.

---

## Step 3 - Then start DSA

When `python_dsa_basics/exercises.py` shows **12/12 exercises passed**:

1. Read `dsa/00_problem_solving/lesson.md` (the 7-step method for every problem).
2. Follow the order in `dsa/README.md`, starting with `dsa/01_basic/01_arrays`:
   run `lesson.py`, solve `exercises.py`, and only then read `solutions.py`.
3. Use the dry-run tools whenever a step is not clear.

---

## Rules that build problem-solving skill

- **Struggle first.** Spend 20-30 minutes on a problem before you look anything up.
- **Write the brute force first**, even if it is slow. Then make it faster.
- **Dry-run a small example** before and after you code.
- **Re-solve the problems you missed** 2-3 days later, without looking.
- **Say the complexity out loud** (time and space) for every solution you write.