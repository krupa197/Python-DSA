"""
STACKS - SOLUTIONS (look only after trying exercises.py!)
=========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Reverse with a stack - O(n). The last character pushed comes out first.
def reverse_with_stack(s):
    stack = list(s)
    out = []
    while stack:
        out.append(stack.pop())
    return "".join(out)


# 2. Valid brackets - O(n).
#    Three ways to fail: wrong partner, closer with an empty stack,
#    leftover openers at the end.
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


# 3. Backspace compare - O(n + m). Build each final text with a stack.
#    (An O(1)-space version walks both strings from the END, counting '#'.)
def backspace_compare(s, t):
    def typed(text):
        stack = []
        for ch in text:
            if ch == "#":
                if stack:
                    stack.pop()
            else:
                stack.append(ch)
        return stack

    return typed(s) == typed(t)


# ---------------- CORE ----------------

# 4. Min stack - every operation O(1).
#    Each entry remembers the minimum of itself and everything below it,
#    so popping automatically "restores" the previous minimum.
class MinStack:
    def __init__(self):
        self._stack = []                    # (value, min at this level)

    def push(self, x):
        m = min(x, self._stack[-1][1]) if self._stack else x
        self._stack.append((x, m))

    def pop(self):
        return self._stack.pop()[0]

    def top(self):
        return self._stack[-1][0]

    def get_min(self):
        return self._stack[-1][1]


# 5. RPN - O(n). The first pop is the RIGHT operand.
def eval_rpn(tokens):
    stack = []
    for tok in tokens:
        if tok in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))    # truncates toward zero
        else:
            stack.append(int(tok))          # int("-11") works for negatives
    return stack[0]


# 6. Next greater - O(n): each index is pushed once and popped once.
#    The stack holds indexes still waiting for an answer (values decreasing).
def next_greater(nums):
    result = [-1] * len(nums)
    stack = []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x
        stack.append(i)
    return result


# 7. Daily temperatures - O(n). Same as 6, but record the distance.
def daily_temperatures(temps):
    result = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


# 8. Simplify path - O(n). Empty parts and "." do nothing; ".." pops.
def simplify_path(path):
    stack = []
    for part in path.split("/"):
        if part == "..":
            if stack:
                stack.pop()
        elif part and part != ".":
            stack.append(part)
    return "/" + "/".join(stack)


# ---------------- CHALLENGE ----------------

# 9. Largest rectangle - O(n).
#    Increasing stack of indexes. When bar j is popped by a shorter bar at i,
#    bar j's rectangle spans (new top, i) exclusive: width = i - top - 1.
#    A sentinel 0 at the end flushes every remaining bar.
def largest_rectangle(heights):
    stack = []
    best = 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best


# 10. Trapping rain water - O(n) time, O(1) space with two pointers.
#     Water at i = min(max_left, max_right) - h[i]. Move the side with the
#     SMALLER max: its water level is already decided by that max.
def trap(heights):
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0
    while left < right:
        if heights[left] < heights[right]:
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1
    return water


# 11. Basic calculator - O(n).
#     result = value of the current level so far, sign = sign of the next number.
#     '(' saves the outer level on the stack; ')' folds the inner result back in.
def calculate(s):
    stack = []
    result, sign, num = 0, 1, 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch in "+-":
            result += sign * num
            num = 0
            sign = 1 if ch == "+" else -1
        elif ch == "(":
            stack.append((result, sign))
            result, sign = 0, 1
        elif ch == ")":
            result += sign * num
            num = 0
            outer_result, outer_sign = stack.pop()
            result = outer_result + outer_sign * result
        # spaces are ignored
    return result + sign * num


# 12. Remove k digits - O(n). Greedy with an increasing stack:
#     a bigger digit before a smaller one is the best digit to delete.
def remove_k_digits(num, k):
    stack = []
    for d in num:
        while k and stack and stack[-1] > d:
            stack.pop()
            k -= 1
        stack.append(d)
    if k:
        stack = stack[:-k]                  # still need deletions: cut the end
    return "".join(stack).lstrip("0") or "0"


if __name__ == "__main__":
    run_tests(TESTS, globals())