"""
SPARSE TABLES & BINARY LIFTING - EXERCISES
==========================================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.

Sparse table template (memorize it):
    lg[i] = lg[i // 2] + 1                       # floor(log2(i))
    table[0] = arr
    table[j][i] = f(table[j-1][i], table[j-1][i + 2^(j-1)])
    query(l, r): k = lg[r - l + 1]
                 f(table[k][l], table[k][r - 2^k + 1])   # O(1) if f is idempotent

Binary lifting template:
    up[0][v] = parent[v]
    up[j][v] = up[j-1][ up[j-1][v] ]             # (-1 stays -1)
    jump k:  for every bit j set in k: v = up[j][v]

Questions to ask:
    - Does the data ever CHANGE? If yes, a sparse table is the wrong tool.
    - Is the operation idempotent (f(x, x) == x)? Then O(1) queries work.
    - Am I asked to jump MANY steps along parents / "next" pointers? Binary lifting.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Return lg where lg[i] = floor(log2(i)) for 1 <= i <= n (lg[0] = 0).
#    build_log(8) -> [0, 0, 1, 1, 2, 2, 2, 2, 3]
#    Target: O(n), no math.log (floating point can be off by one!).
#    Hint 1: lg[i] = lg[i // 2] + 1.
def build_log(n):
    raise NotImplementedError


# 2. Range MINIMUM in O(1) per query on a static array.
#    SparseMin([5, 2, 8, 1, 9, 3]).query(1, 4) -> 1
#    Target: O(n log n) build, O(1) query.
#    Hint 1: level j holds the min of every block of length 2^j.
#    Hint 2: a query uses two (maybe overlapping) blocks of length 2^k.
class SparseMin:
    def __init__(self, nums):
        pass

    def query(self, l, r):
        raise NotImplementedError


# 3. Answer many range-MAX queries (inclusive [l, r]). Return the answers.
#    range_max_queries([12, 18, 6, 9, 15, 4], [(1, 4), (0, 0), (2, 5)]) -> [18, 12, 15]
#    Hint 1: build once, then every query is O(1).
def range_max_queries(nums, queries):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Range GCD in O(1) per query.
#    SparseGCD([12, 18, 6, 9, 15, 4]).query(1, 4) -> 3
#    Hint 1: gcd(x, x) == x, so overlapping blocks are fine.
#    Hint 2: math.gcd.
class SparseGCD:
    def __init__(self, nums):
        pass

    def query(self, l, r):
        raise NotImplementedError


# 5. Range bitwise AND queries.
#    range_and([15, 14, 12, 8, 9], [(0, 1), (2, 4)]) -> [14, 8]
#    Hint 1: is x & x == x? Then the usual sparse table works.
def range_and(nums, queries):
    raise NotImplementedError


# 6. For each query, return max(nums[l..r]) - min(nums[l..r]).
#    max_minus_min([3, 1, 4, 1, 5, 9, 2, 6], [(0, 3), (2, 6)]) -> [3, 8]
#    Hint 1: two sparse tables, one for min and one for max.
def max_minus_min(nums, queries):
    raise NotImplementedError


# 7. k-th ancestor in a tree. parent[0] == -1 (the root).
#    get(node, k) -> the k-th ancestor, or -1 if it does not exist (k >= 0).
#    KthAncestor(7, [-1, 0, 0, 1, 1, 2, 2]): get(3, 1) -> 1, get(5, 2) -> 0,
#    get(6, 3) -> -1
#    Target: O(n log n) build, O(log n) per query.
#    Hint 1: up[j][v] = the 2^j-th ancestor.
#    Hint 2: jump once for each 1-bit of k; stop at -1.
class KthAncestor:
    def __init__(self, n, parent):
        pass

    def get(self, node, k):
        raise NotImplementedError


# 8. Distance (number of edges) between two nodes of a tree, for many queries.
#    parent[i] < i for every non-root node, parent[0] == -1.
#    tree_distance(7, [-1, 0, 0, 1, 1, 2, 2], [(3, 4), (3, 5)]) -> [2, 4]
#    Hint 1: distance = depth[u] + depth[v] - 2 * depth[lca(u, v)].
#    Hint 2: because parent[i] < i, depths can be filled left to right.
def tree_distance(n, parent, queries):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Lowest common ancestor for many queries, with binary lifting.
#    lca_queries(7, [-1, 0, 0, 1, 1, 2, 2], [(3, 4), (3, 5), (5, 6)]) -> [1, 0, 2]
#    Target: O(n log n) build, O(log n) per query.
#    Hint 1: lift the deeper node to the same depth first.
#    Hint 2: then jump BOTH by the largest 2^j that keeps them different;
#            the answer is the parent where they stop.
def lca_queries(n, parent, queries):
    raise NotImplementedError


# 10. Longest subarray with max - min <= limit (you solved it with monotonic
#     deques in 01_basic/06_queues - now use sparse tables).
#     longest_within_limit([10, 1, 2, 4, 7, 2], 5) -> 4
#     Target: O(n log n).
#     Hint 1: if a window is valid, every smaller window inside it is valid too,
#             so a two-pointer (or binary search on the length) works.
#     Hint 2: O(1) range max and range min make each window check O(1).
def longest_within_limit(nums, limit):
    raise NotImplementedError


# 11. Index of the minimum in nums[l..r]; on ties, the SMALLEST index.
#     range_min_index([5, 2, 8, 2, 9, 1], [(0, 3), (2, 4), (0, 5)]) -> [1, 3, 5]
#     Hint 1: store INDEXES in the table instead of values.
#     Hint 2: combine(i, j): the one with the smaller value, ties -> smaller
#             index. Still idempotent, so O(1) queries work.
def range_min_index(nums, queries):
    raise NotImplementedError


# 12. Jumping along "next" pointers. nxt[i] is where you go from i in one step
#     (every node has exactly one next; there may be cycles).
#     For each query (start, k) return where you are after k steps.
#     k can be as large as 10**12.
#     jump_queries([1, 2, 0, 4, 4], [(0, 5), (3, 10**9)]) -> [2, 4]
#     Target: O(n log K) build, O(log K) per query.
#     Hint 1: simulating k steps is far too slow.
#     Hint 2: binary lifting with up[j][i] = position after 2^j steps; you need
#             about 41 levels for k up to 10**12 (2^40 ~ 1.1 * 10**12).
def jump_queries(nxt, queries):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
TREE = [-1, 0, 0, 1, 1, 2, 2]
#            0
#          /   \
#         1     2
#        / \   / \
#       3   4 5   6


def _sparse_min(cls):
    st = cls([5, 2, 8, 1, 9, 3])
    return [st.query(0, 2), st.query(1, 4), st.query(4, 5), st.query(3, 3), st.query(0, 5)]


def _sparse_min_brute(cls):
    nums = [(i * 37) % 101 for i in range(300)]
    st = cls(nums)
    return all(st.query(l, r) == min(nums[l:r + 1])
               for l in range(0, 300, 7) for r in range(l, 300, 11))


def _sparse_gcd(cls):
    st = cls([12, 18, 6, 9, 15, 4])
    return [st.query(1, 4), st.query(0, 1), st.query(4, 5), st.query(0, 0)]


def _kth(cls):
    t = cls(7, TREE)
    return [t.get(3, 1), t.get(5, 2), t.get(6, 3), t.get(0, 1), t.get(4, 0)]


def _kth_chain(cls):
    t = cls(100, [-1] + list(range(99)))
    return [t.get(99, 64), t.get(99, 99), t.get(99, 100), t.get(50, 37)]


TESTS = {
    "build_log": [
        ("n=8", lambda f: f(8), [0, 0, 1, 1, 2, 2, 2, 2, 3]),
        ("n=1", lambda f: f(1), [0, 0]),
        ("lg[1024] and lg[1023]", lambda f: (f(1024)[1024], f(1024)[1023]), (10, 9)),
    ],
    "SparseMin": [
        ("[5,2,8,1,9,3]", _sparse_min, [2, 1, 3, 1, 1]),
        ("300 values vs brute force", _sparse_min_brute, True),
    ],
    "range_max_queries": [
        ("example", lambda f: f([12, 18, 6, 9, 15, 4], [(1, 4), (0, 0), (2, 5)]), [18, 12, 15]),
        ("single element", lambda f: f([7], [(0, 0)]), [7]),
    ],
    "SparseGCD": [
        ("[12,18,6,9,15,4]", _sparse_gcd, [3, 6, 1, 12]),
    ],
    "range_and": [
        ("example", lambda f: f([15, 14, 12, 8, 9], [(0, 1), (0, 2), (2, 4), (3, 4), (4, 4)]),
         [14, 12, 8, 8, 9]),
    ],
    "max_minus_min": [
        ("example", lambda f: f([3, 1, 4, 1, 5, 9, 2, 6], [(0, 3), (2, 6), (5, 7), (4, 4)]),
         [3, 8, 7, 0]),
    ],
    "KthAncestor": [
        ("7-node tree", _kth, [1, 0, -1, -1, 4]),
        ("chain of 100", _kth_chain, [35, 0, -1, 13]),
    ],
    "tree_distance": [
        ("7-node tree", lambda f: f(7, TREE, [(3, 4), (3, 5), (3, 1), (0, 6), (6, 6)]), [2, 4, 1, 2, 0]),
    ],
    "lca_queries": [
        ("7-node tree", lambda f: f(7, TREE, [(3, 4), (3, 5), (5, 6), (3, 1), (4, 4)]), [1, 0, 2, 1, 4]),
        ("chain", lambda f: f(5, [-1, 0, 1, 2, 3], [(4, 2), (1, 3)]), [2, 1]),
    ],
    "longest_within_limit": [
        ("[8,2,4,7], 4", lambda f: f([8, 2, 4, 7], 4), 2),
        ("[10,1,2,4,7,2], 5", lambda f: f([10, 1, 2, 4, 7, 2], 5), 4),
        ("[4,2,2,2,4,4,2,2], 0", lambda f: f([4, 2, 2, 2, 4, 4, 2, 2], 0), 3),
    ],
    "range_min_index": [
        ("ties -> leftmost", lambda f: f([5, 2, 8, 2, 9, 1], [(0, 3), (2, 4), (0, 5), (2, 2)]), [1, 3, 5, 2]),
    ],
    "jump_queries": [
        ("cycle + tail", lambda f: f([1, 2, 0, 4, 4], [(0, 1), (0, 5), (3, 1), (3, 10 ** 9), (2, 3)]),
         [1, 2, 4, 4, 2]),
        ("k = 10**12", lambda f: f([1, 2, 0, 4, 4], [(1, 10 ** 12), (0, 0)]), [2, 0]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())