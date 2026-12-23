"""
SEGMENT TREES - EXERCISES
=========================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
On every problem ask:
    1. What does ONE node store?        (a sum, a min, a count, a tuple ...)
    2. How do two children COMBINE?     (must be associative)
    3. What is the IDENTITY for "no overlap"?   (0, +inf, -inf, None ...)
    4. Point updates or RANGE updates?  (range -> lazy propagation)
    5. Are the values huge? -> compress them to ranks 0..k-1 first.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Range sum with point updates.
#    NumArray([1, 3, 5]): sum_range(0, 2) -> 9; update(1, 2); sum_range(0, 2) -> 8
#    Target: O(log n) for both operations.
#    Hint 1: the iterative tree from the lesson: leaves at t[n..2n-1].
#    Hint 2: update the leaf, then recompute every parent up to the root.
class NumArray:
    def __init__(self, nums):
        pass

    def update(self, i, val):
        raise NotImplementedError

    def sum_range(self, l, r):
        raise NotImplementedError


# 2. Range MINIMUM with point updates.
#    RangeMin([5, 2, 8, 1, 9]): query_min(0, 2) -> 2, query_min(1, 4) -> 1
#    Hint 1: same tree, combine = min.
#    Hint 2: the identity for "no overlap" is +infinity, not 0!
class RangeMin:
    def __init__(self, nums):
        pass

    def update(self, i, val):
        raise NotImplementedError

    def query_min(self, l, r):
        raise NotImplementedError


# 3. Show the array layout of an ITERATIVE sum tree (size 2n, leaves at
#    t[n..2n-1], t[k] = t[2k] + t[2k+1]). Return t[1:] (t[0] is unused).
#    tree_layout([5, 8, 6, 3]) -> [22, 13, 9, 5, 8, 6, 3]
#    Hint 1: copy nums into the second half, then fill k = n-1 down to 1.
def tree_layout(nums):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. For each element, how many SMALLER elements are to its right?
#    count_smaller([5, 2, 6, 1]) -> [2, 1, 1, 0]
#    Target: O(n log n).
#    Hint 1: walk from right to left, keeping counts of values seen so far.
#    Hint 2: compress values to ranks; a sum tree over ranks answers
#            "how many seen values are < x" with one range query.
def count_smaller(nums):
    raise NotImplementedError


# 5. Number of inversions: pairs i < j with nums[i] > nums[j].
#    count_inversions([2, 4, 1, 3, 5]) -> 3
#    Target: O(n log n).
#    Hint 1: walk left to right; for each x count EARLIER values bigger than x.
def count_inversions(nums):
    raise NotImplementedError


# 6. Range add + range sum.
#    RangeAddSum([1, 2, 3, 4, 5]): add(1, 3, 10) -> array is [1, 12, 13, 14, 5];
#    sum(0, 4) -> 45
#    Target: O(log n) for both operations.
#    Hint 1: updating each element one by one is O(n) per add.
#    Hint 2: lazy propagation: store a pending "add v" note on fully covered nodes.
class RangeAddSum:
    def __init__(self, nums):
        pass

    def add(self, l, r, v):
        raise NotImplementedError

    def sum(self, l, r):
        raise NotImplementedError


# 7. Length of the longest STRICTLY increasing subsequence.
#    lis_length([10, 9, 2, 5, 3, 7, 101, 18]) -> 4    (2, 3, 7, 101)
#    Target: O(n log n).
#    Hint 1: best[x] = 1 + max(best[y] for every earlier value y < x).
#    Hint 2: a MAX tree over compressed values answers that max in O(log n).
def lis_length(nums):
    raise NotImplementedError


# 8. Flight bookings. bookings[i] = [first, last, seats] reserves `seats` on
#    every flight first..last (flights are numbered 1..n). Return the total
#    seats booked on each flight.
#    corp_flight_bookings([[1,2,10],[2,3,20],[2,5,25]], 5) -> [10, 55, 45, 25, 25]
#    Hint 1: it is "range add, then read every point".
#    Hint 2: a lazy tree works; so does a difference array (+v at first,
#            -v after last, then prefix sums). Write both!
def corp_flight_bookings(bookings, n):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Maximum subarray sum inside a RANGE, with point updates.
#    MaxSubarrayTree([-2, 1, -3, 4, -1, 2, 1, -5, 4]): query(0, 8) -> 6
#    Target: O(log n) per operation.
#    Hint 1: a single number per node is not enough to combine two halves.
#    Hint 2: store (total, best_prefix, best_suffix, best). For left L and right R:
#            total  = L.total + R.total
#            prefix = max(L.prefix, L.total + R.prefix)
#            suffix = max(R.suffix, R.total + L.suffix)
#            best   = max(L.best, R.best, L.suffix + R.prefix)
class MaxSubarrayTree:
    def __init__(self, nums):
        pass

    def update(self, i, val):
        raise NotImplementedError

    def query(self, l, r):
        raise NotImplementedError


# 10. Falling squares. positions[i] = [left, side]: a square of that side
#     falls with its left edge at x = left and lands on whatever is below
#     (squares that only touch at an edge do not stack). After each drop,
#     return the height of the tallest stack so far.
#     falling_squares([[1, 2], [2, 3], [6, 1]]) -> [2, 5, 5]
#     Hint 1: a square covers the integer x-positions left .. left + side - 1.
#     Hint 2: compress those coordinates. For each square: h = side + max over
#             its range; then raise the whole range to h (lazy "chmax" works,
#             because the new h is >= everything in the range).
def falling_squares(positions):
    raise NotImplementedError


# 11. Count range sums: number of subarrays whose sum lies in [lower, upper].
#     count_range_sum([-2, 5, -1], -2, 2) -> 3
#     Target: O(n log n).
#     Hint 1: sum(i..j) = P[j+1] - P[i]. For each prefix p, count EARLIER
#             prefixes q with p - upper <= q <= p - lower.
#     Hint 2: compress all prefix values; a count tree + bisect finds the
#             rank range for [p - upper, p - lower].
def count_range_sum(nums, lower, upper):
    raise NotImplementedError


# 12. Order statistics on values 0..max_value:
#       add(x), remove(x) (x is present), kth(k) -> k-th smallest (1-based).
#     KthTracker(10): add 5, 1, 7, 1 -> kth(3) = 5
#     Target: O(log max_value) per operation.
#     Hint 1: a count tree over the VALUES 0..max_value.
#     Hint 2: kth: start at the root; if the left child's count >= k go left,
#             else subtract it from k and go right. Stop at a leaf.
class KthTracker:
    def __init__(self, max_value):
        pass

    def add(self, x):
        raise NotImplementedError

    def remove(self, x):
        raise NotImplementedError

    def kth(self, k):
        raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _num_array(cls):
    a = cls([1, 3, 5])
    out = [a.sum_range(0, 2)]
    a.update(1, 2)
    out += [a.sum_range(0, 2), a.sum_range(1, 1), a.sum_range(2, 2)]
    return out


def _num_array_big(cls):
    nums = [(i * 37) % 101 - 50 for i in range(500)]
    a = cls(nums[:])
    ok = True
    for step in range(300):
        i = (step * 13) % 500
        v = (step * 7) % 23 - 11
        a.update(i, v)
        nums[i] = v
        l, r = (step * 3) % 500, (step * 11) % 500
        l, r = min(l, r), max(l, r)
        ok = ok and a.sum_range(l, r) == sum(nums[l:r + 1])
    return ok


def _range_min(cls):
    t = cls([5, 2, 8, 1, 9])
    out = [t.query_min(0, 2), t.query_min(1, 4)]
    t.update(3, 10)
    out += [t.query_min(1, 4), t.query_min(3, 4), t.query_min(2, 2)]
    return out


def _range_add(cls):
    t = cls([1, 2, 3, 4, 5])
    t.add(1, 3, 10)
    out = [t.sum(0, 4), t.sum(2, 2)]
    t.add(0, 4, -1)
    out += [t.sum(3, 4), t.sum(0, 1)]
    return out


def _max_sub(cls):
    t = cls([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    out = [t.query(0, 8), t.query(0, 2), t.query(6, 8)]
    t.update(7, 5)
    out += [t.query(0, 8), t.query(7, 7)]
    return out


def _kth(cls):
    t = cls(10)
    for x in (5, 1, 7, 1):
        t.add(x)
    out = [t.kth(1), t.kth(2), t.kth(3), t.kth(4)]
    t.remove(1)
    out.append(t.kth(2))
    t.add(9)
    out += [t.kth(4), t.kth(1)]
    return out


TESTS = {
    "NumArray": [
        ("[1,3,5] example", _num_array, [9, 8, 2, 5]),
        ("500 values, 300 updates vs brute force", _num_array_big, True),
    ],
    "RangeMin": [
        ("[5,2,8,1,9]", _range_min, [2, 1, 2, 9, 8]),
    ],
    "tree_layout": [
        ("[5,8,6,3]", lambda f: f([5, 8, 6, 3]), [22, 13, 9, 5, 8, 6, 3]),
        ("[1,2,3] (odd n)", lambda f: f([1, 2, 3]), [6, 5, 1, 2, 3]),
    ],
    "count_smaller": [
        ("[5,2,6,1]", lambda f: f([5, 2, 6, 1]), [2, 1, 1, 0]),
        ("[-1]", lambda f: f([-1]), [0]),
        ("[-1,-1]", lambda f: f([-1, -1]), [0, 0]),
        ("[3,2,1]", lambda f: f([3, 2, 1]), [2, 1, 0]),
    ],
    "count_inversions": [
        ("[8,4,2,1]", lambda f: f([8, 4, 2, 1]), 6),
        ("[2,4,1,3,5]", lambda f: f([2, 4, 1, 3, 5]), 3),
        ("sorted", lambda f: f([1, 2, 3]), 0),
        ("duplicates don't count", lambda f: f([2, 2, 1]), 2),
    ],
    "RangeAddSum": [
        ("add / sum", _range_add, [45, 13, 17, 11]),
    ],
    "lis_length": [
        ("example", lambda f: f([10, 9, 2, 5, 3, 7, 101, 18]), 4),
        ("[0,1,0,3,2,3]", lambda f: f([0, 1, 0, 3, 2, 3]), 4),
        ("all equal (strict)", lambda f: f([7, 7, 7, 7]), 1),
    ],
    "corp_flight_bookings": [
        ("example", lambda f: f([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5), [10, 55, 45, 25, 25]),
        ("n=2", lambda f: f([[1, 2, 10], [2, 2, 15]], 2), [10, 25]),
    ],
    "MaxSubarrayTree": [
        ("query / update", _max_sub, [6, 1, 4, 15, 5]),
    ],
    "falling_squares": [
        ("example", lambda f: f([[1, 2], [2, 3], [6, 1]]), [2, 5, 5]),
        ("touching edges don't stack", lambda f: f([[100, 100], [200, 100]]), [100, 100]),
        ("exact stack", lambda f: f([[1, 5], [2, 2], [1, 1]]), [5, 7, 7]),
    ],
    "count_range_sum": [
        ("example", lambda f: f([-2, 5, -1], -2, 2), 3),
        ("[0]", lambda f: f([0], 0, 0), 1),
        ("all ones", lambda f: f([1, 1, 1], 2, 2), 2),
    ],
    "KthTracker": [
        ("add / remove / kth", _kth, [1, 1, 5, 7, 5, 9, 1]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())