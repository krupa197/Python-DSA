"""
FENWICK TREES - EXERCISES
=========================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.

Fenwick template (1-INDEXED - memorize it):
    tree = [0] * (n + 1)
    def add(i, v):                    # a[i] += v
        while i <= n: tree[i] += v; i += i & -i
    def prefix(i):                    # a[1] + ... + a[i]
        s = 0
        while i > 0: s += tree[i]; i -= i & -i
        return s

Questions to ask on every problem:
    - What does position i in the tree mean? (an index? a VALUE rank? a time?)
    - Is my input 0-indexed? Then shift by +1 before touching the tree.
    - Do I need "how many seen so far are < x"? -> BIT over compressed values.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. The lowest set bit of i (i >= 1).
#    lowbit(12) -> 4   (12 = 1100 in binary)      lowbit(7) -> 1
#    Hint 1: Python's two's complement trick: i & -i.
def lowbit(i):
    raise NotImplementedError


# 2. A Fenwick tree, 1-indexed:
#      add(i, v)        a[i] += v
#      prefix_sum(i)    a[1] + ... + a[i]   (prefix_sum(0) == 0)
#      range_sum(l, r)  a[l] + ... + a[r]
#    Target: O(log n) per operation.
#    Hint 1: copy the template from the top of this file - then re-type it
#            from memory until you can.
#    Hint 2: range_sum = prefix_sum(r) - prefix_sum(l - 1).
class Fenwick:
    def __init__(self, n):
        pass

    def add(self, i, v):
        raise NotImplementedError

    def prefix_sum(self, i):
        raise NotImplementedError

    def range_sum(self, l, r):
        raise NotImplementedError


# 3. Range sum with SET updates, 0-indexed (same as segment trees exercise 1).
#    NumArray([1, 3, 5]): sum_range(0, 2) -> 9; update(1, 2); sum_range(0, 2) -> 8
#    Hint 1: a Fenwick tree only knows "add". Keep a copy of the array and
#            add the DIFFERENCE (new - old).
#    Hint 2: index i of the array is position i + 1 in the tree.
class NumArray:
    def __init__(self, nums):
        pass

    def update(self, i, val):
        raise NotImplementedError

    def sum_range(self, l, r):
        raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. For each element, how many SMALLER elements are to its right?
#    count_smaller([5, 2, 6, 1]) -> [2, 1, 1, 0]
#    Target: O(n log n).
#    Hint 1: walk from the right; the tree counts values seen so far.
#    Hint 2: compress values to ranks 1..k; "smaller than x" = prefix(rank - 1).
def count_smaller(nums):
    raise NotImplementedError


# 5. Number of inversions (i < j and nums[i] > nums[j]).
#    count_inversions([2, 4, 1, 3, 5]) -> 3
#    Hint 1: walk from the left. After seeing `seen` values, the number of
#            earlier values > x is seen - prefix(rank(x)).
def count_inversions(nums):
    raise NotImplementedError


# 6. Range add + POINT query on an array of n zeros (0-indexed).
#    RangeAddPoint(5): range_add(1, 3, 5); range_add(2, 4, 1)
#    -> get(0..4) = 0, 5, 6, 6, 1
#    Hint 1: store the DIFFERENCE array in the tree.
#    Hint 2: range_add = add(l, +v) and add(r + 1, -v); get(i) = prefix(i).
#            (Don't forget the +1 shift, and skip r + 1 past the end.)
class RangeAddPoint:
    def __init__(self, n):
        pass

    def range_add(self, l, r, v):
        raise NotImplementedError

    def get(self, i):
        raise NotImplementedError


# 7. Count teams: triples i < j < k with r[i] < r[j] < r[k] OR
#    r[i] > r[j] > r[k]. All ratings are distinct.
#    count_teams([2, 5, 3, 4, 1]) -> 3
#    Target: O(n log n)  (brute force over triples is O(n^3)).
#    Hint 1: fix the MIDDLE soldier j. Count smaller/greater on its left and
#            smaller/greater on its right.
#    Hint 2: answer += left_less * right_greater + left_greater * right_less.
#            A BIT gives left_less; the rest follows from counts.
def count_teams(rating):
    raise NotImplementedError


# 8. Reverse pairs: i < j with nums[i] > 2 * nums[j].
#    reverse_pairs([1, 3, 2, 3, 1]) -> 2
#    Target: O(n log n).
#    Hint 1: walk from the left; for each x, count EARLIER values > 2x.
#    Hint 2: compress BOTH the values and their doubles (2x) into one rank
#            table, so you can ask "how many earlier values <= 2x".
def reverse_pairs(nums):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Ordered multiset over values 0..max_value:
#      add(x), remove(x) (x is present),
#      count_less(x) -> how many stored values are < x,
#      kth(k)        -> the k-th smallest stored value (1-based).
#    OrderedMultiset(10): add 5, 1, 7, 1 -> kth(3) = 5, count_less(6) = 3
#    Target: O(log max_value) per operation, INCLUDING kth.
#    Hint 1: value v lives at tree position v + 1.
#    Hint 2: kth by "binary lifting": try steps 2^j from the largest down; move
#            forward while tree[pos + step] < k, subtracting what you skip.
class OrderedMultiset:
    def __init__(self, max_value):
        pass

    def add(self, x):
        raise NotImplementedError

    def remove(self, x):
        raise NotImplementedError

    def count_less(self, x):
        raise NotImplementedError

    def kth(self, k):
        raise NotImplementedError


# 10. 2D range sums with updates (0-indexed).
#     update(r, c, val) sets a cell; sum_region(r1, c1, r2, c2) sums the rectangle.
#     Target: O(log R * log C) per operation.
#     Hint 1: a 2D Fenwick tree: the same two loops, nested (see the lesson).
#     Hint 2: rectangle = P(r2,c2) - P(r1-1,c2) - P(r2,c1-1) + P(r1-1,c1-1).
class NumMatrix:
    def __init__(self, matrix):
        pass

    def update(self, r, c, val):
        raise NotImplementedError

    def sum_region(self, r1, c1, r2, c2):
        raise NotImplementedError


# 11. Range add + RANGE sum with Fenwick trees only (no segment tree), 0-indexed.
#     RangeAddRangeSum([1, 2, 3, 4, 5]): add(1, 3, 10); sum(0, 4) -> 45
#     Target: O(log n) per operation.
#     Hint 1: with a difference array d, prefix(i) = sum over j <= i of
#             d[j] * (i - j + 1) = (i + 1) * sum(d[j]) - sum(d[j] * j).
#     Hint 2: so keep TWO trees: one for d[j], one for d[j] * j.
#             (1-indexed version: prefix(i) = i * S1(i) - S2(i) with
#             add(l, v): B1 += v at l, B2 += v*(l-1) at l, and the
#             opposite at r + 1 with B2 -= v*r.)
class RangeAddRangeSum:
    def __init__(self, nums):
        pass

    def add(self, l, r, v):
        raise NotImplementedError

    def sum(self, l, r):
        raise NotImplementedError


# 12. Queries on a permutation. P starts as [1, 2, ..., m]. For each query q:
#     record the current 0-based position of q in P, then move q to the FRONT.
#     process_queries([3, 1, 2, 1], 5) -> [2, 1, 2, 1]
#     Target: O((n + m) log(n + m))  (moving elements in a list is O(m) each).
#     Hint 1: reserve len(queries) empty slots IN FRONT of the m values.
#     Hint 2: a BIT marks occupied slots: position of q = (occupied slots
#             before it). Moving q = clear its slot, fill the next free
#             front slot (they are used right to left).
def process_queries(queries, m):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _fenwick(cls):
    f = cls(8)
    for i, x in enumerate([5, 8, 6, 3, 2, 7, 2, 6], 1):
        f.add(i, x)
    out = [f.prefix_sum(4), f.range_sum(2, 4)]
    f.add(3, 4)
    out += [f.range_sum(2, 4), f.prefix_sum(0), f.prefix_sum(8)]
    return out


def _num_array(cls):
    a = cls([1, 3, 5])
    out = [a.sum_range(0, 2)]
    a.update(1, 2)
    out += [a.sum_range(0, 2), a.sum_range(1, 1), a.sum_range(2, 2)]
    a.update(1, 2)                     # same value again: nothing changes
    out.append(a.sum_range(0, 2))
    return out


def _range_add_point(cls):
    t = cls(5)
    t.range_add(1, 3, 5)
    t.range_add(2, 4, 1)
    return [t.get(i) for i in range(5)]


def _multiset(cls):
    s = cls(10)
    for x in (5, 1, 7, 1):
        s.add(x)
    out = [s.kth(1), s.kth(2), s.kth(3), s.kth(4), s.count_less(6)]
    s.remove(1)
    out += [s.kth(2), s.count_less(2), s.count_less(0)]
    s.add(0)
    out += [s.kth(1), s.count_less(1)]
    return out


MATRIX = [[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]]


def _num_matrix(cls):
    m = cls([row[:] for row in MATRIX])
    out = [m.sum_region(2, 1, 4, 3)]
    m.update(3, 2, 2)
    out += [m.sum_region(2, 1, 4, 3), m.sum_region(0, 0, 0, 0), m.sum_region(0, 0, 4, 4)]
    return out


def _range_add_sum(cls):
    t = cls([1, 2, 3, 4, 5])
    t.add(1, 3, 10)
    out = [t.sum(0, 4), t.sum(2, 2)]
    t.add(0, 4, -1)
    out += [t.sum(3, 4), t.sum(0, 1)]
    return out


TESTS = {
    "lowbit": [
        ("12", lambda f: f(12), 4),
        ("7", lambda f: f(7), 1),
        ("8", lambda f: f(8), 8),
        ("6", lambda f: f(6), 2),
    ],
    "Fenwick": [
        ("add / prefix / range", _fenwick, [22, 17, 21, 0, 43]),
    ],
    "NumArray": [
        ("[1,3,5]", _num_array, [9, 8, 2, 5, 8]),
    ],
    "count_smaller": [
        ("[5,2,6,1]", lambda f: f([5, 2, 6, 1]), [2, 1, 1, 0]),
        ("[-1]", lambda f: f([-1]), [0]),
        ("[-1,-1]", lambda f: f([-1, -1]), [0, 0]),
    ],
    "count_inversions": [
        ("[8,4,2,1]", lambda f: f([8, 4, 2, 1]), 6),
        ("[2,4,1,3,5]", lambda f: f([2, 4, 1, 3, 5]), 3),
        ("duplicates", lambda f: f([2, 2, 1]), 2),
    ],
    "RangeAddPoint": [
        ("two range adds", _range_add_point, [0, 5, 6, 6, 1]),
    ],
    "count_teams": [
        ("[2,5,3,4,1]", lambda f: f([2, 5, 3, 4, 1]), 3),
        ("[2,1,3]", lambda f: f([2, 1, 3]), 0),
        ("[1,2,3,4]", lambda f: f([1, 2, 3, 4]), 4),
    ],
    "reverse_pairs": [
        ("[1,3,2,3,1]", lambda f: f([1, 3, 2, 3, 1]), 2),
        ("[2,4,3,5,1]", lambda f: f([2, 4, 3, 5, 1]), 3),
        ("negatives", lambda f: f([-5, -5]), 1),
    ],
    "OrderedMultiset": [
        ("add / remove / kth / count_less", _multiset, [1, 1, 5, 7, 3, 5, 1, 0, 0, 1]),
    ],
    "NumMatrix": [
        ("LeetCode example", _num_matrix, [8, 10, 3, 60]),
    ],
    "RangeAddRangeSum": [
        ("add / sum", _range_add_sum, [45, 13, 17, 11]),
    ],
    "process_queries": [
        ("[3,1,2,1], m=5", lambda f: f([3, 1, 2, 1], 5), [2, 1, 2, 1]),
        ("[4,1,2,2], m=4", lambda f: f([4, 1, 2, 2], 4), [3, 1, 2, 0]),
        ("[7,5,5,8,3], m=8", lambda f: f([7, 5, 5, 8, 3], 8), [6, 5, 0, 7, 5]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())