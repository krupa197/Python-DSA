"""
Check that every lesson, exercise file and solution in this repository runs.

    python run_all_checks.py

- every lesson file must run without errors
- every exercises.py must run (unsolved problems show as TODO, which is fine)
- every solutions.py must pass ALL of its tests
Uses only the Python standard library (Python 3.9+).
"""
import glob
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def files():
    basics = os.path.join(ROOT, "python_dsa_basics")
    for f in sorted(glob.glob(os.path.join(basics, "0*.py"))):
        yield f, "lesson"
    yield os.path.join(basics, "exercises.py"), "exercises"
    yield os.path.join(basics, "solutions.py"), "solutions"
    for topic in sorted(glob.glob(os.path.join(ROOT, "dsa", "0[1-3]_*", "*"))):
        for name, kind in (("lesson.py", "lesson"), ("exercises.py", "exercises"),
                           ("solutions.py", "solutions")):
            path = os.path.join(topic, name)
            if os.path.exists(path):
                yield path, kind


def main():
    if sys.version_info < (3, 9):
        print("Python 3.9 or newer is required, found", sys.version.split()[0])
        return 1
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    problems = count = 0
    for path, kind in files():
        count += 1
        rel = os.path.relpath(path, ROOT)
        try:
            r = subprocess.run([sys.executable, path], cwd=os.path.dirname(path), env=env,
                               capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=180)
        except subprocess.TimeoutExpired:
            print(f"FAIL {rel} (timeout)")
            problems += 1
            continue
        out = r.stdout.splitlines()
        last = out[-1] if out else ""
        bad = r.returncode != 0 or any(l.startswith("[FAIL]") for l in out)
        if kind == "solutions" and any(l.startswith("[TODO]") for l in out):
            bad = True
        if bad:
            problems += 1
            print(f"FAIL {rel} | {last}")
            print("     " + "\n     ".join(r.stderr.strip().splitlines()[-10:]))
        else:
            print(f"ok   {rel} | {last}")
    data = os.path.join(ROOT, "dsa_visualizer", "dry_run_data.js")
    if not os.path.exists(data):
        problems += 1
        print("FAIL dsa_visualizer/dry_run_data.js is missing: run python dsa_visualizer/trace_all.py")
    print(f"\nPython {sys.version.split()[0]}: checked {count} files.")
    print("ALL CHECKS PASSED" if problems == 0 else f"{problems} PROBLEM(S) FOUND")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())