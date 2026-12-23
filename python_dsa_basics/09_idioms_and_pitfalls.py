"""
LESSON 09 - Pythonic Idioms and Common Pitfalls
===============================================
Run:  python 09_idioms_and_pitfalls.py

Part A: short, idiomatic tricks that make DSA code faster to write.
Part B: the bugs that most often cost people points in interviews/contests.
"""
import itertools
import sys
from functools import lru_cache

# ===============================================================
# PART A - IDIOMS
# ===============================================================
print("=== PART A: Idioms ===")

# 1. Unpacking
first, *middle, last = [1, 2, 3, 4, 5]
print("1. first/middle/last:", first, middle, last)
q, r = divmod(17, 5)                       # quotient and remainder together
print("   divmod(17, 5):", q, r)

# 2. any / all with generators (short-circuit, O(1) extra memory)
nums = [2, 4, 6, 7]
print("2. any odd:", any(x % 2 for x in nums), "| all positive:", all(x > 0 for x in nums))

# 3. min / max with key, and with default for empty inputs
words = ["pear", "fig", "banana"]
print("3. shortest:", min(words, key=len), "| longest:", max(words, key=len))
print("   max([], default=-1):", max([], default=-1))

# 4. Index of the max value
vals = [3, 9, 2, 9]
print("4. index of max:", max(range(len(vals)), key=lambda i: vals[i]))

# 5. Build strings efficiently and print lists nicely
print("5. joined:", " ".join(map(str, [1, 2, 3])))
print("  ", *[1, 2, 3])                    # star-unpack into print

# 6. Pairs of neighbours: zip(arr, arr[1:])
arr = [1, 3, 6, 10]
print("6. differences:", [b - a for a, b in zip(arr, arr[1:])])
print("   is sorted:", all(a <= b for a, b in zip(arr, arr[1:])))

# 7. itertools - free combinatorics and prefix sums
print("7. accumulate:", list(itertools.accumulate([1, 2, 3, 4])))
print("   combinations:", list(itertools.combinations("abc", 2)))
print("   permutations:", ["".join(p) for p in itertools.permutations("abc")])
print("   product:", list(itertools.product([0, 1], repeat=2)))

# 8. Memoized recursion in two lines (top-down DP)
@lru_cache(maxsize=None)
def climb(n):                              # ways to climb n stairs (1 or 2 steps)
    return 1 if n <= 1 else climb(n - 1) + climb(n - 2)


print("8. climb(30):", climb(30))

# 9. Sentinel values
INF = float("inf")
best = INF
for x in [7, 3, 9]:
    best = min(best, x)
print("9. min via INF sentinel:", best)

# 10. Fast input for big inputs on online judges
#     import sys
#     input = sys.stdin.readline           # much faster than input()
#     n = int(input())
#     arr = list(map(int, input().split()))
print("10. use sys.stdin.readline for large inputs")

# ===============================================================
# PART B - PITFALLS
# ===============================================================
print("\n=== PART B: Pitfalls ===")

# 1. sort() returns None
a = [3, 1, 2]
result = a.sort()
print("1. a.sort() returns", result, "-> use sorted(a) if you need a value")

# 2. Modifying a list while iterating over it skips elements
data = [2, 4, 6, 7]
for x in data:
    if x % 2 == 0:
        data.remove(x)                     # BUG
print("2. buggy remove evens:", data, "(should be [7])")
data = [2, 4, 6, 7]
data = [x for x in data if x % 2 != 0]     # FIX: build a new list
print("   fixed:", data)

# 3. Shared inner lists
bad = [[0] * 3] * 2
bad[0][0] = 1
good = [[0] * 3 for _ in range(2)]
good[0][0] = 1
print("3. [[0]*3]*2 ->", bad, "| comprehension ->", good)

# 4. Mutable default arguments (see Lesson 03): use None instead of []

# 5. Shadowing built-ins
list_ = [1, 2]                             # OK
# list = [1, 2]   <- after this, list("abc") would crash. Avoid names like
#                    list, dict, set, sum, min, max, len, str, id, input.
print("4/5. never name variables list, sum, max, ...")

# 6. Float comparisons
print("6. 0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3,
      "| use abs(x - y) < 1e-9:", abs(0.1 + 0.2 - 0.3) < 1e-9)

# 7. Integer vs float division
print("7. 7 / 2 =", 7 / 2, "| 7 // 2 =", 7 // 2, "-> indexes need //")
# arr[len(arr) / 2] -> TypeError: list indices must be integers

# 8. Negative floor division
print("8. -7 // 2 =", -7 // 2, "| int(-7 / 2) =", int(-7 / 2))

# 9. Off-by-one with range
n = 5
print("9. range(n) ends at", list(range(n))[-1], "| range(1, n + 1) ends at",
      list(range(1, n + 1))[-1])

# 10. 'is' vs '=='
x = [1, 2]
y = [1, 2]
print("10. x == y:", x == y, "| x is y:", x is y, "-> use 'is' only with None")

# 11. Storing a reference instead of a copy in backtracking
result, path = [], []
for v in [1, 2]:
    path.append(v)
    result.append(path)                    # BUG: same list object twice
print("11. buggy:", result, "| fix: result.append(path[:])")

# 12. Recursion limit
print("12. recursion limit is", sys.getrecursionlimit(),
      "-> sys.setrecursionlimit(10**6) or use an explicit stack")

# 13. String concatenation in a loop
s = ""
for i in range(5):
    s += str(i)                            # fine for small n, O(n^2) worst case
print("13. prefer ''.join(parts):", "".join(str(i) for i in range(5)))

# 14. Empty containers
empty = []
print("14. check 'if not arr:' before arr[0] or max(arr); max([]) raises ValueError")

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Use itertools.combinations to count pairs in [1, 5, 3, 3, 2] summing to 6.
# 2. Fix pitfall 11 and print [[1], [1, 2]].
# 3. Use zip(arr, arr[1:]) to find the largest jump in [1, 4, 5, 11, 12].