"""
LESSON 08 - Big-O Complexity
============================
Run:  python 08_big_o_complexity.py

Big-O describes how the running time (or memory) GROWS as the input size n
grows. It ignores constants and keeps the dominant term:
    3n^2 + 10n + 7  ->  O(n^2)

Common classes, fastest to slowest:
    O(1)        constant      dict lookup, list[i], append
    O(log n)    logarithmic   binary search, heap push/pop
    O(n)        linear        one loop over the data
    O(n log n)  linearithmic  sorting
    O(n^2)      quadratic     two nested loops over the data
    O(2^n)      exponential   all subsets, naive recursive fibonacci
    O(n!)       factorial     all permutations
"""
import time
import math


def timeit(fn, *args, repeat=3):
    """Return the best run time of fn(*args) in milliseconds."""
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        fn(*args)
        best = min(best, time.perf_counter() - start)
    return best * 1000


# ---------------------------------------------------------------
# 1. HOW FAST DO THE CLASSES GROW?
# ---------------------------------------------------------------
print("--- 1. Growth table (number of steps) ---")
print(f"{'n':>8} {'log n':>8} {'n log n':>12} {'n^2':>14}")
for n in [10, 100, 1_000, 10_000, 100_000]:
    print(f"{n:>8} {math.log2(n):>8.1f} {n * math.log2(n):>12.0f} {n * n:>14}")
# Rule of thumb: Python does about 10^7 simple steps per second.
# So with n = 10^5:  O(n log n) ~ 1.7 * 10^6 steps -> fine
#                    O(n^2)     ~ 10^10 steps      -> far too slow!

# ---------------------------------------------------------------
# 2. COUNTING STEPS IN CODE
# ---------------------------------------------------------------
print("\n--- 2. Recognizing complexity ---")


def get_first(arr):            # O(1): no loop, same work for any n
    return arr[0]


def total(arr):                # O(n): one pass
    s = 0
    for x in arr:
        s += x
    return s


def has_duplicate_slow(arr):   # O(n^2): every pair
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                return True
    return False


def has_duplicate_fast(arr):   # O(n): set gives O(1) lookups
    seen = set()
    for x in arr:
        if x in seen:
            return True
        seen.add(x)
    return False


def halving_steps(n):          # O(log n): n is halved every step
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


print("halving 1,000,000 to 1 takes", halving_steps(1_000_000), "steps")
# Two loops one AFTER another: O(n) + O(n) = O(n)
# Two loops one INSIDE another: O(n) * O(n) = O(n^2)
# A loop over n that does binary search inside: O(n log n)

# ---------------------------------------------------------------
# 3. MEASURE IT: O(n^2) vs O(n)
# ---------------------------------------------------------------
print("\n--- 3. Timing: duplicate check (no duplicates = worst case) ---")
print(f"{'n':>6} {'O(n^2) ms':>12} {'O(n) ms':>10}")
for n in [500, 1000, 2000, 4000]:
    data = list(range(n))
    slow = timeit(has_duplicate_slow, data, repeat=1)
    fast = timeit(has_duplicate_fast, data)
    print(f"{n:>6} {slow:>12.2f} {fast:>10.3f}")
print("Doubling n -> O(n^2) time grows ~4x, O(n) time grows ~2x.")

# ---------------------------------------------------------------
# 4. HIDDEN COSTS OF BUILT-IN OPERATIONS
# ---------------------------------------------------------------
print("\n--- 4. 'x in list' vs 'x in set' ---")
n = 100_000
as_list = list(range(n))
as_set = set(as_list)
queries = list(range(n - 200, n))  # values near the end -> worst case for a list


def search_all(container):
    return sum(1 for q in queries if q in container)


print(f"200 lookups in list: {timeit(search_all, as_list):8.2f} ms   O(n) each")
print(f"200 lookups in set : {timeit(search_all, as_set):8.3f} ms   O(1) each")

print("\n--- pop(0) on a list vs popleft() on a deque ---")
from collections import deque


def drain_list(n):
    arr = list(range(n))
    while arr:
        arr.pop(0)             # O(n) each -> O(n^2) total


def drain_deque(n):
    dq = deque(range(n))
    while dq:
        dq.popleft()           # O(1) each -> O(n) total


print(f"list.pop(0)   x 50000: {timeit(drain_list, 50_000, repeat=1):8.2f} ms")
print(f"deque.popleft x 50000: {timeit(drain_deque, 50_000, repeat=1):8.2f} ms")

# Cheat sheet of common operations:
#   list:  a[i], a[i]=x, append, pop()      O(1)
#          insert(0,x), pop(0), x in a,
#          remove, index, slicing a[i:j]   O(n)  (slice: O(j - i))
#          sort                            O(n log n)
#   dict / set:  get, set, del, in         O(1) average
#   deque: append/appendleft/pop/popleft   O(1)
#   heapq: heappush / heappop              O(log n),  heapify O(n)
#   string s + t                           O(len(s) + len(t))

# ---------------------------------------------------------------
# 5. SPACE COMPLEXITY
# ---------------------------------------------------------------
# Extra memory also counts:
#   reverse in place with two pointers   -> O(1) extra space
#   arr[::-1] makes a new list           -> O(n) extra space
#   recursion depth d uses the call stack -> O(d) space
#   a seen-set of n items                 -> O(n) space
# Many optimizations TRADE space for time (e.g. the set in has_duplicate_fast).

# ---------------------------------------------------------------
# 6. READ THE CONSTRAINTS TO GUESS THE TARGET COMPLEXITY
# ---------------------------------------------------------------
#   n <= 10 to 12     O(n!)            permutations / brute force
#   n <= 20 to 25     O(2^n)           subsets / backtracking
#   n <= 500          O(n^3)
#   n <= 5,000        O(n^2)
#   n <= 10^6         O(n log n) or O(n)
#   n >= 10^9         O(log n) or O(1) (math / binary search)

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. What is the complexity of:  for i in range(n): for j in range(i): ...
#    (hint: 0 + 1 + ... + (n-1) = n(n-1)/2)
# 2. Time sorted(list) for n = 10^5 and 10^6. Does it grow like n log n?
# 3. Write an O(n) function to find the max, and an O(n^2) one. Time both.