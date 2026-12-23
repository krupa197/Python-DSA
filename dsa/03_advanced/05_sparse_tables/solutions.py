"""
SPARSE TABLES & BINARY LIFTING - SOLUTIONS (look only after trying exercises.py!)
=================================================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
import math

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- helpers ----------------

class _Sparse:
    """Generic sparse table for an IDEMPOTENT f: O(n log n) build, O(1) query."""

    def __init__(self, arr, f):
        n = len(arr)
        self.f = f
        self.lg = build_log(n)
        self.table = [list(arr)]
        j = 1
        while (1 << j) <= n:
            prev, half = self.table[-1], 1 << (j - 1)
            self.table.append([f(prev[i], prev[i + half]) for i in range(n - (1 << j) + 1)])
            j += 1

    def query(self, l, r):
        k = self.lg[r - l + 1]
        return self.f(self.table[k][l], self.table[k][r - (1 << k) + 1])


class _Lifting:
    """Binary lifting over a parent array (-1 = no parent), with depths."""

    def __init__(self, parent):
        n = len(parent)
        self.LOG = max(1, n.bit_length())
        self.up = [list(parent)]
        for _ in range(1, self.LOG):
            prev = self.up[-1]
            self.up.append([-1 if prev[v] == -1 else prev[prev[v]] for v in range(n)])
        self.depth = [0] * n
        for v in range(n):                    # parent[v] < v, so parents come first
            if parent[v] != -1:
                self.depth[v] = self.depth[parent[v]] + 1

    def kth(self, v, k):
        if k >= (1 << self.LOG):              # deeper than the tree can be
            return -1
        j = 0
        while k and v != -1:
            if k & 1:
                v = self.up[j][v]
            k >>= 1
            j += 1
        return v

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        u = self.kth(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        for j in range(self.LOG - 1, -1, -1):
            if self.up[j][u] != self.up[j][v]:
                u, v = self.up[j][u], self.up[j][v]
        return self.up[0][u]


# ---------------- WARM-UP ----------------

# 1. Integer floor(log2) table - O(n). i // 2 has exactly one bit less.
def build_log(n):
    lg = [0] * (n + 1)
    for i in range(2, n + 1):
        lg[i] = lg[i // 2] + 1
    return lg


# 2. Range min - two overlapping blocks of length 2^k cover [l, r].
class SparseMin:
    def __init__(self, nums):
        self.st = _Sparse(nums, min)

    def query(self, l, r):
        return self.st.query(l, r)


# 3. Range max - same table with f = max; each query O(1).
def range_max_queries(nums, queries):
    st = _Sparse(nums, max)
    return [st.query(l, r) for l, r in queries]


# ---------------- CORE ----------------

# 4. Range gcd - gcd(x, x) = x, so the overlap is harmless.
class SparseGCD:
    def __init__(self, nums):
        self.st = _Sparse(nums, math.gcd)

    def query(self, l, r):
        return self.st.query(l, r)


# 5. Range AND - x & x = x: idempotent too.
def range_and(nums, queries):
    st = _Sparse(nums, lambda a, b: a & b)
    return [st.query(l, r) for l, r in queries]


# 6. Max - min - two tables built once, two O(1) lookups per query.
def max_minus_min(nums, queries):
    mx, mn = _Sparse(nums, max), _Sparse(nums, min)
    return [mx.query(l, r) - mn.query(l, r) for l, r in queries]


# 7. k-th ancestor - one jump per 1-bit of k: O(log n).
class KthAncestor:
    def __init__(self, n, parent):
        self.bl = _Lifting(parent)

    def get(self, node, k):
        return self.bl.kth(node, k)


# 8. Tree distance - depth[u] + depth[v] - 2 * depth[lca].
def tree_distance(n, parent, queries):
    bl = _Lifting(parent)
    return [bl.depth[u] + bl.depth[v] - 2 * bl.depth[bl.lca(u, v)] for u, v in queries]


# ---------------- CHALLENGE ----------------

# 9. LCA - level the depths, then jump both while their ancestors differ.
def lca_queries(n, parent, queries):
    bl = _Lifting(parent)
    return [bl.lca(u, v) for u, v in queries]


# 10. Longest window with max - min <= limit - two pointers, O(1) checks.
#     Valid windows shrink to valid windows, so 'left' never moves back:
#     O(n log n) build + O(n) scan.
def longest_within_limit(nums, limit):
    mx, mn = _Sparse(nums, max), _Sparse(nums, min)
    left = best = 0
    for right in range(len(nums)):
        while mx.query(left, right) - mn.query(left, right) > limit:
            left += 1
        best = max(best, right - left + 1)
    return best


# 11. Index of the minimum - store indexes; the combine picks the smaller
#     value, and on a tie the smaller index. Picking one of two inputs keeps
#     it idempotent, so overlapping blocks still work.
def range_min_index(nums, queries):
    def better(i, j):
        if nums[i] != nums[j]:
            return i if nums[i] < nums[j] else j
        return min(i, j)

    st = _Sparse(list(range(len(nums))), better)
    return [st.query(l, r) for l, r in queries]


# 12. Huge jumps - up[j][i] = position after 2^j steps; 41 levels cover 10^12.
#     O(n log K) build, O(log K) per query. Cycles are no problem: the table
#     just follows the pointers.
def jump_queries(nxt, queries):
    LOG = 41
    up = [list(nxt)]
    for _ in range(1, LOG):
        prev = up[-1]
        up.append([prev[prev[i]] for i in range(len(nxt))])
    out = []
    for start, k in queries:
        v, j = start, 0
        while k:
            if k & 1:
                v = up[j][v]
            k >>= 1
            j += 1
        out.append(v)
    return out


if __name__ == "__main__":
    run_tests(TESTS, globals())