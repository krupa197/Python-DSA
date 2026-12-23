"""
LESSON 03 - Functions and Recursion
===================================
Run:  python 03_functions_and_recursion.py

Functions let you name a piece of logic. Recursion is a function that
calls itself. It is the heart of trees, DFS, backtracking and divide & conquer.
"""
import sys
from functools import lru_cache

# ---------------------------------------------------------------
# 1. DEFINING FUNCTIONS
# ---------------------------------------------------------------
print("--- 1. Basics ---")


def add(a, b):
    """Return a + b. (This text is a docstring.)"""
    return a + b


print("add(2, 3) =", add(2, 3))


# A function without 'return' returns None
def greet(name):
    print("hello", name)


result = greet("Bob")
print("greet returned:", result)


# Return MULTIPLE values (really a tuple), then unpack them
def min_max(nums):
    return min(nums), max(nums)


lo, hi = min_max([4, 9, 1, 7])
print("min =", lo, "max =", hi)

# ---------------------------------------------------------------
# 2. ARGUMENTS: default values, keyword arguments, type hints
# ---------------------------------------------------------------
print("\n--- 2. Arguments ---")


def power(base, exp=2):           # exp has a default value
    return base ** exp


print(power(5), power(2, 10), power(exp=3, base=2))


# Type hints are optional and NOT enforced. They are documentation.
# LeetCode uses them:  def twoSum(self, nums: List[int], target: int) -> List[int]
def average(nums: list[float]) -> float:
    return sum(nums) / len(nums) if nums else 0.0


print("average:", average([1, 2, 3, 4]))


# PITFALL: never use a mutable default like [] or {}.
# The SAME list is shared across every call.
def bad_append(x, items=[]):
    items.append(x)
    return items


def good_append(x, items=None):
    if items is None:
        items = []              # a fresh list on every call
    items.append(x)
    return items


print("bad :", bad_append(1), bad_append(2))    # [1, 2] [1, 2]  (surprise!)
print("good:", good_append(1), good_append(2))  # [1] [2]

# ---------------------------------------------------------------
# 3. SCOPE and NESTED FUNCTIONS (the "helper" pattern)
# ---------------------------------------------------------------
print("\n--- 3. Scope ---")


def count_evens(nums):
    count = 0

    def visit(x):               # inner helper can READ outer variables
        nonlocal count          # ...but needs 'nonlocal' to REASSIGN them
        if x % 2 == 0:
            count += 1

    for x in nums:
        visit(x)
    return count


print("evens:", count_evens([1, 2, 4, 5, 6]))
# This exact shape (outer function + inner recursive helper + nonlocal answer)
# is how most DFS / tree solutions are written.

# Lambda = a small one-line anonymous function, mostly used as a sort key
square = lambda x: x * x
print("square(7) =", square(7))
pairs = [(1, "b"), (3, "a"), (2, "c")]
print("sorted by letter:", sorted(pairs, key=lambda p: p[1]))

# Functions are values: you can pass them around
print("map:", list(map(square, [1, 2, 3])))

# ---------------------------------------------------------------
# 4. RECURSION
# ---------------------------------------------------------------
# Every recursive function needs:
#   1) a BASE CASE   - the smallest problem, answered directly
#   2) a RECURSIVE CASE - solve a smaller version, then combine
print("\n--- 4. Recursion ---")


def factorial(n):
    if n <= 1:                  # base case
        return 1
    return n * factorial(n - 1)  # recursive case: smaller problem


print("5! =", factorial(5))
# Call trace: factorial(5) = 5 * factorial(4) = 5 * 4 * factorial(3) ... = 120


def sum_list(nums, i=0):
    """Sum of nums[i:], recursively."""
    if i == len(nums):
        return 0
    return nums[i] + sum_list(nums, i + 1)


print("sum_list:", sum_list([3, 1, 4, 1, 5]))


def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


print("reverse:", reverse_string("python"))


# Binary search, recursive version: halves the problem each call -> O(log n)
def binary_search(arr, target, lo, hi):
    if lo > hi:
        return -1               # base case: empty range, not found
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search(arr, target, mid + 1, hi)
    return binary_search(arr, target, lo, mid - 1)


sorted_arr = [1, 3, 5, 7, 9, 11]
print("index of 7:", binary_search(sorted_arr, 7, 0, len(sorted_arr) - 1))

# ---------------------------------------------------------------
# 5. RECURSION THAT BRANCHES (and why memoization matters)
# ---------------------------------------------------------------
print("\n--- 5. Fibonacci & memoization ---")
calls = 0


def fib_slow(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)   # two calls -> O(2^n)


print("fib_slow(20) =", fib_slow(20), "using", calls, "calls")


# Memoization: remember answers you already computed -> O(n)
# This is the first step toward Dynamic Programming.
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


print("fib_memo(80) =", fib_memo(80))


# Python can memoize for you with a decorator
@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print("fib(100) =", fib(100))

# ---------------------------------------------------------------
# 6. BACKTRACKING PREVIEW - generate all subsets
# ---------------------------------------------------------------
print("\n--- 6. Backtracking preview ---")


def subsets(nums):
    result = []
    current = []

    def backtrack(i):
        if i == len(nums):              # made a choice for every element
            result.append(current[:])   # store a COPY of current
            return
        current.append(nums[i])         # choice 1: include nums[i]
        backtrack(i + 1)
        current.pop()                   # undo the choice
        backtrack(i + 1)                # choice 2: skip nums[i]

    backtrack(0)
    return result


print("subsets of [1,2,3]:", subsets([1, 2, 3]))

# ---------------------------------------------------------------
# 7. RECURSION LIMIT
# ---------------------------------------------------------------
print("\n--- 7. Recursion limit ---")
print("default recursion limit:", sys.getrecursionlimit())
# Python stops deep recursion (about 1000 levels) with RecursionError.
# For deep inputs (e.g. a 10^5-node linked list) either:
#   - raise the limit: sys.setrecursionlimit(10**6), or
#   - rewrite the recursion as a loop with your own stack (Lesson 06).
try:
    factorial(5000)
except RecursionError:
    print("factorial(5000) -> RecursionError (too deep)")

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Write power_rec(x, n) that computes x**n recursively in O(log n):
#    x^n = (x^(n//2))^2, times x if n is odd.
# 2. Write count_down(n) that prints n, n-1, ..., 1 recursively.
# 3. Write is_palindrome(s) recursively: compare s[0] and s[-1], recurse on s[1:-1].
# 4. Change subsets() to generate all permutations of [1, 2, 3].