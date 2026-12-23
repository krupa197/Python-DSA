"""
DRY-RUN TRACE BUILDER
=====================
Builds a line-by-line dry run of EVERY exercise in both courses.

    python trace_all.py          -> dry runs of the official solutions  (dry_run_data.js)
    python trace_all.py --mine   -> dry runs of YOUR code in exercises.py (dry_run_mine.js)

Then open dry_run.html in your browser.

How it works: each function runs on one of its test inputs while Python's
sys.settrace() records every line that executes and the variables after it.
Re-run this script after you change any code.
"""
import ast
import glob
import importlib
import inspect
import json
import os
import reprlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAX_STEPS = 300
MINE = "--mine" in sys.argv


class _Stop(BaseException):
    """Raised inside the tracer to stop very long runs."""


def _fields(obj):
    if hasattr(obj, "__dict__"):
        return list(vars(obj).items())
    out = []
    for cls in type(obj).__mro__:
        for name in getattr(cls, "__slots__", ()):
            if hasattr(obj, name):
                out.append((name, getattr(obj, name)))
    return out


class ShortRepr(reprlib.Repr):
    """Short, readable values (long lists are cut, objects show their fields)."""

    def __init__(self):
        super().__init__()
        self.maxlist = self.maxtuple = self.maxset = self.maxfrozenset = self.maxdeque = 10
        self.maxdict = 8
        self.maxstring = 40
        self.maxother = 70
        self.maxlevel = 3

    def repr_instance(self, obj, level):
        if type(obj).__repr__ is object.__repr__:
            if level <= 0:
                return type(obj).__name__ + "(...)"
            inner = ", ".join(f"{k}={self.repr1(v, level - 1)}" for k, v in _fields(obj)[:4])
            return f"{type(obj).__name__}({inner})"
        return super().repr_instance(obj, level)


R = ShortRepr()


def _shown(v):
    return not (inspect.ismodule(v) or inspect.isfunction(v) or inspect.isclass(v)
                or inspect.isbuiltin(v) or inspect.ismethod(v))


class Recorder:
    def __init__(self, filename, max_line):
        self.filename, self.max_line = filename, max_line
        self.steps, self.frames, self.next_id = [], {}, 0

    def _snap(self, frame):
        return {k: R.repr(v) for k, v in frame.f_locals.items() if _shown(v)}

    def _emit(self, step):
        self.steps.append(step)
        if len(self.steps) > MAX_STEPS:
            raise _Stop

    def _line_done(self, frame, info):
        """The line that just finished: record which variables changed."""
        if info["last"] is None:
            return
        snap = self._snap(frame)
        diff = {k: v for k, v in snap.items() if info["vars"].get(k) != v}
        info["vars"] = snap
        self._emit({"k": "line", "l": info["last"], "f": info["id"], "d": diff})

    def global_trace(self, frame, event, arg):
        code = frame.f_code
        if (event != "call" or code.co_filename != self.filename
                or code.co_name.startswith("<") or code.co_firstlineno > self.max_line):
            return None
        snap = self._snap(frame)
        info = {"id": self.next_id, "last": None, "vars": snap}
        self.next_id += 1
        self.frames[frame] = info
        self._emit({"k": "call", "l": code.co_firstlineno, "f": info["id"], "fn": code.co_name, "d": snap})
        return self.local_trace

    def local_trace(self, frame, event, arg):
        info = self.frames.get(frame)
        if info is None:
            return None
        if event == "line":
            self._line_done(frame, info)
            info["last"] = frame.f_lineno
        elif event == "return":
            self._line_done(frame, info)
            self._emit({"k": "ret", "l": info["last"] or frame.f_code.co_firstlineno,
                        "f": info["id"], "v": R.repr(arg)})
            del self.frames[frame]
        return self.local_trace


def comment_above(lines, lineno):
    """The comment block directly above a def/class: (first line number, text lines)."""
    i, out = lineno - 2, []
    while i >= 0 and lines[i].strip().startswith("#"):
        out.append(lines[i].strip())
        i -= 1
    out.reverse()
    text = [c[2:] if c.startswith("# ") else c.lstrip("#") for c in out]
    text = [t for t in text if t.strip() and set(t.strip()) - set("-=")]
    return i + 2, text


def top_defs(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    lines = src.splitlines()
    defs = {}
    for node in ast.parse(src).body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            first = min([node.lineno] + [d.lineno for d in node.decorator_list])
            start, text = comment_above(lines, first)
            defs[node.name] = {"start": start, "end": node.end_lineno, "text": text}
    return lines, defs


def run(call, obj, path, max_line):
    rec = Recorder(path, max_line)
    got, status = None, "ok"
    sys.settrace(rec.global_trace)
    try:
        got = call(obj)
    except _Stop:
        status = "truncated"
    except NotImplementedError:
        status = "todo"
    except Exception as e:                      # show the error in the dry run
        status, got = "error", f"{type(e).__name__}: {e}"
    finally:
        sys.settrace(None)
    return rec, got, status


def trace_problem(name, obj, cases, path, max_line, defs, ex_defs):
    chosen = None
    for desc, call, expected in cases:         # prefer the first case that finishes
        rec, got, status = run(call, obj, path, max_line)
        if chosen is None or chosen[4] == "truncated":
            chosen = (desc, expected, rec, got, status)
        if status != "truncated":
            break
    desc, expected, rec, got, status = chosen
    if status == "ok":
        status = "pass" if got == expected else "fail"
    visited = {s["l"] for s in rec.steps}
    main = defs.get(name)
    blocks = [[main["start"], main["end"]]] if main else []
    blocks += sorted([d["start"], d["end"]] for d in defs.values()
                     if d is not main and any(d["start"] <= ln <= d["end"] for ln in visited))
    return {
        "name": name,
        "desc": ex_defs.get(name, {}).get("text", []),
        "idea": [] if MINE else (main or {}).get("text", []),
        "input": desc, "expected": R.repr(expected),
        "got": got if status == "error" else R.repr(got),
        "status": status, "blocks": blocks, "steps": rec.steps,
    }


def build_topic(dirpath, title):
    for m in ("exercises", "solutions"):
        sys.modules.pop(m, None)
    sys.path.insert(0, dirpath)
    old = os.getcwd()
    os.chdir(dirpath)
    try:
        ex = importlib.import_module("exercises")
        mod = ex if MINE else importlib.import_module("solutions")
    finally:
        os.chdir(old)
        sys.path.remove(dirpath)
    path = mod.__file__
    lines, defs = top_defs(path)
    _, ex_defs = top_defs(ex.__file__)
    max_line = len(lines) + 1
    if MINE:                                   # don't trace the test helpers
        for i, line in enumerate(lines, 1):
            if "TEST RUNNER" in line or line.startswith("# TESTS"):
                max_line = i
                break
    problems = [trace_problem(name, getattr(mod, name, None), cases, path, max_line, defs, ex_defs)
                for name, cases in ex.TESTS.items()]
    return {"title": title, "file": os.path.relpath(path, ROOT), "src": lines, "problems": problems}


def topics():
    yield os.path.join(ROOT, "python_dsa_basics"), "Python basics - exercises"
    for level in sorted(glob.glob(os.path.join(ROOT, "dsa", "0[1-3]_*"))):
        lvl = os.path.basename(level).split("_", 1)[1].title()
        for t in sorted(glob.glob(os.path.join(level, "*"))):
            if os.path.exists(os.path.join(t, "solutions.py")):
                name = os.path.basename(t).split("_", 1)[1].replace("_", " ").title()
                yield t, f"{lvl} - {name}"


def main():
    out = {"mode": "mine" if MINE else "solutions", "max_steps": MAX_STEPS, "topics": []}
    totals = {}
    for dirpath, title in topics():
        topic = build_topic(dirpath, title)
        out["topics"].append(topic)
        counts = {}
        for p in topic["problems"]:
            counts[p["status"]] = counts.get(p["status"], 0) + 1
            totals[p["status"]] = totals.get(p["status"], 0) + 1
        steps = sum(len(p["steps"]) for p in topic["problems"])
        print(f"{title:<40} {len(topic['problems']):>3} problems, {steps:>5} steps  {counts}")
    name = "dry_run_mine.js" if MINE else "dry_run_data.js"
    var = "DRY_RUN_MINE" if MINE else "DRY_RUN"
    path = os.path.join(HERE, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(f"window.{var} = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print(f"\nTOTAL {sum(totals.values())} problems {totals}")
    print(f"wrote {path} ({os.path.getsize(path) // 1024} KB). Now open dry_run.html")


if __name__ == "__main__":
    main()