"""
DSA LEVEL 3 - TOPIC 5: SPARSE TABLES (and binary lifting)
=========================================================
Run:  python lesson.py

Prerequisite: 01_arrays, 02_segment_trees, 01_binary_trees.

Contents
  1. The problem: MANY range queries on an array that NEVER changes
  2. The idea: precompute answers for every block of length 2^j
  3. Building the table in O(n log n)
  4. O(1) range minimum: two overlapping blocks
  5. Why overlap is fine for min / max / gcd but NOT for sum ("idempotent")
  6. O(log n) range sum: disjoint blocks
  7. The same doubling idea on trees: binary lifting (k-th ancestor)
  8. Lowest common ancestor with binary lifting
  9. Which range-query tool?
"""
import math

# =================================================================
# 1. THE PROBLEM
# =================================================================
# A fixed array and up to 10^5 (or 10^6) queries "min of a[l..r]".
#                      build        query     updates?
#   scan each query    -            O(n)      yes
#   segment tree       O(n)         O(log n)  yes
#   sparse table       O(n log n)   O(1)      NO (static data only)
# When the data never changes, a sparse table gives the fastest queries.

# =================================================================
# 2. THE IDEA
# =================================================================
# table[j][i] = min of the block that starts at i and has length 2^j:
#     a[i .. i + 2^j - 1]
# Level 0 is the array itself. Each level is built from the one below:
#     table[j][i] = min(table[j-1][i], table[j-1][i + 2^(j-1)])
# (a block of length 2^j = two halves of length 2^(j-1)).
#
#   a = [5, 2, 8, 1, 9, 3]
#   j=0 (len 1): 5 2 8 1 9 3
#   j=1 (len 2): 2 2 1 1 3          min(a[i], a[i+1])
#   j=2 (len 4): 1 1 1              min of two length-2 blocks


# =================================================================
# 3. BUILDING
# =================================================================
def build_log(n):
    """lg[i] = floor(log2(i)) for i = 1..n (lg[0] is unused)."""
    lg = [0] * (n + 1)
    for i in range(2, n + 1):
        lg[i] = lg[i // 2] + 1
    return lg


class SparseTable:
    def __init__(self, arr, f=min):
        n = len(arr)
        self.f = f
        self.lg = build_log(n)
        self.table = [list(arr)]
        j = 1
        while (1 << j) <= n:                     # O(n log n) total
            prev, half = self.table[-1], 1 << (j - 1)
            self.table.append([f(prev[i], prev[i + half])
                               for i in range(n - (1 << j) + 1)])
            j += 1

    def query(self, l, r):                       # inclusive, O(1)
        k = self.lg[r - l + 1]                   # largest 2^k that fits in the range
        return self.f(self.table[k][l], self.table[k][r - (1 << k) + 1])


print("=== 3. Building ===")
a = [5, 2, 8, 1, 9, 3]
st = SparseTable(a)
for j, row in enumerate(st.table):
    print(f"  level {j} (blocks of {1 << j}): {row}")
print("  log table lg[1..8]:", build_log(8)[1:])

# =================================================================
# 4. O(1) QUERY
# =================================================================
# For [l, r] with length L, take k = floor(log2(L)). Two blocks of length 2^k,
# one starting at l and one ENDING at r, together cover the whole range:
#
#   l                         r
#   [=========== 2^k ===]
#            [=== 2^k ===========]
#
# They may overlap in the middle - for min, counting an element twice is fine.
print("\n=== 4. O(1) range min ===")
for l, r in [(0, 2), (1, 4), (4, 5), (0, 5)]:
    print(f"  min{a[l:r + 1]} = {st.query(l, r)}")

# =================================================================
# 5. IDEMPOTENT OPERATIONS
# =================================================================
# An operation is IDEMPOTENT if f(x, x) == x: min, max, gcd, AND (&), OR (|).
# Overlap only repeats elements, which does not change the answer.
# Sum is NOT idempotent (x + x != x): the overlap would be counted twice.
print("\n=== 5. Other idempotent operations ===")
nums = [12, 18, 6, 9, 15, 4]
print("  max[1..4] =", SparseTable(nums, max).query(1, 4))
print("  gcd[1..4] =", SparseTable(nums, math.gcd).query(1, 4))
print("  OR[0..2]  =", SparseTable([1, 2, 4], lambda x, y: x | y).query(0, 2))


# =================================================================
# 6. RANGE SUM: DISJOINT BLOCKS, O(log n)
# =================================================================
# Split [l, r] into blocks that do NOT overlap: walk from the largest power
# of two down, and take a block whenever it still fits.
# (For sums, prefix sums are simpler and O(1) - this just shows the technique.)
class SparseSum:
    def __init__(self, arr):
        self.st = SparseTable(arr, lambda x, y: x + y)

    def query(self, l, r):
        total = 0
        for j in range(len(self.st.table) - 1, -1, -1):
            if l + (1 << j) - 1 <= r:
                total += self.st.table[j][l]
                l += 1 << j
        return total


print("\n=== 6. Range sum with disjoint blocks ===")
ss = SparseSum([5, 8, 6, 3, 2, 7, 2, 6])
print("  sum[1..3] =", ss.query(1, 3), "| sum[0..7] =", ss.query(0, 7))


# =================================================================
# 7. BINARY LIFTING: k-th ANCESTOR IN A TREE
# =================================================================
# The same doubling idea on a tree: up[j][v] = the 2^j-th ancestor of v.
#   up[0][v] = parent[v]
#   up[j][v] = up[j-1][ up[j-1][v] ]     (jump 2^(j-1), then 2^(j-1) again)
# To jump k levels, write k in binary and make one jump per 1-bit: O(log n).
#
#            0
#          /   \
#         1     2
#        / \   / \
#       3   4 5   6
parent = [-1, 0, 0, 1, 1, 2, 2]


class BinaryLifting:
    def __init__(self, parent):
        n = len(parent)
        self.LOG = max(1, n.bit_length())
        self.up = [parent[:]]
        for j in range(1, self.LOG):
            prev = self.up[-1]
            self.up.append([-1 if prev[v] == -1 else prev[prev[v]] for v in range(n)])
        self.depth = [0] * n
        for v in range(n):                       # parents come before children here
            if parent[v] != -1:
                self.depth[v] = self.depth[parent[v]] + 1

    def kth_ancestor(self, v, k):
        for j in range(self.LOG):
            if v == -1:
                break
            if (k >> j) & 1:
                v = self.up[j][v]
        return -1 if k >> self.LOG else v

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        u = self.kth_ancestor(u, self.depth[u] - self.depth[v])   # same depth
        if u == v:
            return u
        for j in range(self.LOG - 1, -1, -1):    # jump both while they stay apart
            if self.up[j][u] != self.up[j][v]:
                u, v = self.up[j][u], self.up[j][v]
        return self.up[0][u]


print("\n=== 7. k-th ancestor ===")
bl = BinaryLifting(parent)
print("  1st ancestor of 3:", bl.kth_ancestor(3, 1), "| 2nd of 5:", bl.kth_ancestor(5, 2),
      "| 3rd of 6:", bl.kth_ancestor(6, 3))

# =================================================================
# 8. LCA WITH BINARY LIFTING
# =================================================================
# 1. lift the deeper node until both are at the same depth
# 2. if they meet, done; otherwise jump both up by the largest 2^j that keeps
#    them DIFFERENT. They end just below the LCA, so return their parent.
# O(n log n) build, O(log n) per query. Distance(u, v) =
#   depth[u] + depth[v] - 2 * depth[lca(u, v)]
print("\n=== 8. LCA ===")
for u, v in [(3, 4), (3, 5), (5, 6), (3, 1)]:
    print(f"  lca({u}, {v}) = {bl.lca(u, v)}")

# =================================================================
# 9. WHICH RANGE-QUERY TOOL?
# =================================================================
#   static array, range SUM                   -> prefix sums, O(1)
#   static array, range MIN / MAX / GCD       -> sparse table, O(1)
#   updates + range sum                       -> Fenwick tree
#   updates + range min / max / anything      -> segment tree
#   range updates                             -> lazy segment tree
#   k-th ancestor / LCA, many queries         -> binary lifting
print("\nDone. Now open exercises.py!")