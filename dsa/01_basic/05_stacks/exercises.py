"""
STACKS - EXERCISES
==================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
Ask yourself on every problem: "what is the MOST RECENT unfinished thing?"
If the answer matters, you probably need a stack.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Reverse a string using a stack (a Python list with append / pop).
#    reverse_with_stack("hello") -> "olleh"
#    Hint 1: push every character, then pop them all.
def reverse_with_stack(s):
    raise NotImplementedError


# 2. Valid brackets: (), [], {} correctly nested and closed.
#    is_valid("([]{})") -> True     is_valid("([)]") -> False
#    Hint 1: push openers; a closer must match the top.
#    Hint 2: at the end the stack must be empty. And what if a closer
#            arrives when the stack is already empty?
def is_valid(s):
    raise NotImplementedError


# 3. '#' is a backspace. Do s and t give the same text after typing?
#    backspace_compare("ab#c", "ad#c") -> True    (both are "ac")
#    Hint 1: build the final text of each string with a stack.
def backspace_compare(s, t):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Stack with push, pop, top and get_min - ALL in O(1).
#    Hint 1: a single "current minimum" variable breaks when you pop it.
#    Hint 2: store, with every item, the minimum at that moment.
class MinStack:
    def __init__(self):
        pass

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def top(self):
        raise NotImplementedError

    def get_min(self):
        raise NotImplementedError


# 5. Evaluate Reverse Polish Notation. Tokens are integers or + - * /.
#    Division truncates toward zero (use int(a / b)).
#    eval_rpn(["2", "1", "+", "3", "*"]) -> 9      ((2 + 1) * 3)
#    Hint 1: numbers go on the stack; an operator pops two.
#    Hint 2: the FIRST pop is the RIGHT operand (matters for - and /).
def eval_rpn(tokens):
    raise NotImplementedError


# 6. For each element, the first larger element to its right, or -1.
#    next_greater([2, 1, 2, 4, 3]) -> [4, 2, 4, -1, -1]
#    Target: O(n).
#    Hint 1: brute force scans right from every index: O(n^2).
#    Hint 2: keep a stack of indexes still WAITING for an answer.
def next_greater(nums):
    raise NotImplementedError


# 7. For each day, how many days until a warmer temperature (0 if never).
#    daily_temperatures([73,74,75,71,69,72,76,73]) -> [1,1,4,2,1,1,0,0]
#    Target: O(n).
#    Hint 1: it is problem 6, but the answer is a distance (i - j).
def daily_temperatures(temps):
    raise NotImplementedError


# 8. Simplify a Unix path.
#    simplify_path("/a/./b/../../c/") -> "/c"
#    "." = stay, ".." = go up (not above the root), "//" = "/".
#    Hint 1: path.split("/") gives the parts (some are empty).
#    Hint 2: a stack of folder names; ".." pops if possible.
def simplify_path(path):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Largest rectangle in a histogram (bar width 1).
#    largest_rectangle([2, 1, 5, 6, 2, 3]) -> 10    (bars 5 and 6, height 5)
#    Target: O(n).
#    Hint 1: for each bar, how far left and right can a rectangle of its
#            height extend? Until the first SHORTER bar on each side.
#    Hint 2: an increasing stack of indexes. When a bar is popped, the current
#            index is its right limit and the new top is its left limit.
def largest_rectangle(heights):
    raise NotImplementedError


# 10. Trapping rain water: how much water stays between the bars?
#     trap([0,1,0,2,1,0,1,3,2,1,2,1]) -> 6
#     Target: O(n).
#     Hint 1: water above bar i = min(tallest to the left, tallest to the right) - height[i].
#     Hint 2 (stack): a decreasing stack; when a taller bar arrives, pop the
#             "floor" and fill the layer between the new top and the current bar.
#             (Two pointers or prefix-max arrays also work. Try more than one!)
def trap(heights):
    raise NotImplementedError


# 11. Basic calculator: + - ( ) and spaces, non-negative integers, and a
#     unary minus like "-(2+3)". No eval()!
#     calculate("(1+(4+5+2)-3)+(6+8)") -> 23
#     Hint 1: without parentheses, keep a running result and a sign (+1/-1).
#     Hint 2: on '(' push (result, sign) and start fresh; on ')' finish the
#             inner result, then combine: outer_result + outer_sign * inner.
def calculate(s):
    raise NotImplementedError


# 12. Remove k digits from a number (given as a string) to make it as SMALL
#     as possible. Strip leading zeros; return "0" if nothing is left.
#     remove_k_digits("1432219", 3) -> "1219"
#     Target: O(n).
#     Hint 1: a smaller digit should not sit after a bigger one, if you can help it.
#     Hint 2: an increasing stack: pop while the top is bigger than the new
#             digit and k > 0. If k is still > 0 at the end, cut from the end.
def remove_k_digits(num, k):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _min_stack(cls):
    s = cls()
    s.push(-2)
    s.push(0)
    s.push(-3)
    out = [s.get_min()]
    s.pop()
    out += [s.top(), s.get_min()]
    s.push(-5)
    s.push(-5)
    s.pop()
    out.append(s.get_min())
    return out


TESTS = {
    "reverse_with_stack": [
        ("'hello'", lambda f: f("hello"), "olleh"),
        ("''", lambda f: f(""), ""),
    ],
    "is_valid": [
        ("'([]{})'", lambda f: f("([]{})"), True),
        ("'([)]'", lambda f: f("([)]"), False),
        ("'(('", lambda f: f("(("), False),
        ("')('", lambda f: f(")("), False),
        ("''", lambda f: f(""), True),
    ],
    "backspace_compare": [
        ("ab#c / ad#c", lambda f: f("ab#c", "ad#c"), True),
        ("ab## / c#d#", lambda f: f("ab##", "c#d#"), True),
        ("a#c / b", lambda f: f("a#c", "b"), False),
        ("### / ''", lambda f: f("###", ""), True),
    ],
    "MinStack": [
        ("push/pop/top/get_min", _min_stack, [-3, 0, -2, -5]),
    ],
    "eval_rpn": [
        ("2 1 + 3 *", lambda f: f(["2", "1", "+", "3", "*"]), 9),
        ("4 13 5 / +", lambda f: f(["4", "13", "5", "/", "+"]), 6),
        ("long, with -11",
         lambda f: f(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]), 22),
    ],
    "next_greater": [
        ("[2,1,2,4,3]", lambda f: f([2, 1, 2, 4, 3]), [4, 2, 4, -1, -1]),
        ("[5,4,3]", lambda f: f([5, 4, 3]), [-1, -1, -1]),
        ("[]", lambda f: f([]), []),
    ],
    "daily_temperatures": [
        ("example", lambda f: f([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0]),
        ("[30,60,90]", lambda f: f([30, 60, 90]), [1, 1, 0]),
    ],
    "simplify_path": [
        ("/home/", lambda f: f("/home/"), "/home"),
        ("/../", lambda f: f("/../"), "/"),
        ("/home//foo/", lambda f: f("/home//foo/"), "/home/foo"),
        ("/a/./b/../../c/", lambda f: f("/a/./b/../../c/"), "/c"),
    ],
    "largest_rectangle": [
        ("[2,1,5,6,2,3]", lambda f: f([2, 1, 5, 6, 2, 3]), 10),
        ("[2,4]", lambda f: f([2, 4]), 4),
        ("[3,3,3]", lambda f: f([3, 3, 3]), 9),
        ("[1]", lambda f: f([1]), 1),
    ],
    "trap": [
        ("[0,1,0,2,1,0,1,3,2,1,2,1]", lambda f: f([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6),
        ("[4,2,0,3,2,5]", lambda f: f([4, 2, 0, 3, 2, 5]), 9),
        ("[]", lambda f: f([]), 0),
    ],
    "calculate": [
        ("'1 + 1'", lambda f: f("1 + 1"), 2),
        ("' 2-1 + 2 '", lambda f: f(" 2-1 + 2 "), 3),
        ("'(1+(4+5+2)-3)+(6+8)'", lambda f: f("(1+(4+5+2)-3)+(6+8)"), 23),
        ("'-(2+3)'", lambda f: f("-(2+3)"), -5),
        ("'10 - (20 - 5)'", lambda f: f("10 - (20 - 5)"), -5),
    ],
    "remove_k_digits": [
        ("1432219, 3", lambda f: f("1432219", 3), "1219"),
        ("10200, 1", lambda f: f("10200", 1), "200"),
        ("10, 2", lambda f: f("10", 2), "0"),
        ("112, 1", lambda f: f("112", 1), "11"),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())