"""
Shared test runner for every exercises.py / solutions.py in the dsa/ course.
You never need to edit this file.

Usage inside an exercises file:

    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    from grader import run_tests

    TESTS = {
        "function_name": [
            ("description", lambda f: f(1, 2), expected_value),
        ],
    }
    if __name__ == "__main__":
        run_tests(TESTS, globals())

'f' is whatever is defined under that name: a function OR a class.
"""


def run_tests(tests, namespace):
    passed_ex = todo_ex = 0
    for i, (name, cases) in enumerate(tests.items(), 1):
        fn = namespace.get(name)
        if fn is None:
            print(f"[FAIL] {i:>2}. {name}  (not defined)")
            continue
        failures = []
        todo = False
        for desc, call, expected in cases:
            try:
                got = call(fn)
            except NotImplementedError:
                todo = True
                break
            except Exception as e:  # show the error instead of crashing
                failures.append(f"{name}({desc}) raised {type(e).__name__}: {e}")
                continue
            if got != expected:
                failures.append(f"{name}({desc}) returned {got!r}, expected {expected!r}")
        if todo:
            todo_ex += 1
            print(f"[TODO] {i:>2}. {name}")
        elif failures:
            print(f"[FAIL] {i:>2}. {name}")
            for msg in failures:
                print("         ", msg)
        else:
            passed_ex += 1
            print(f"[PASS] {i:>2}. {name}")
    print(f"\n{passed_ex}/{len(tests)} exercises passed, {todo_ex} still TODO.")
    return passed_ex