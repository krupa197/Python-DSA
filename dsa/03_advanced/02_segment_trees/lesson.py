"""
DSA LEVEL 3 - TOPIC 2: SEGMENT TREES
====================================
Run:  python lesson.py

Prerequisite: 01_arrays (prefix sums), 01_binary_trees, 03_heaps (array layout).

Contents
  1. The problem: range queries AND updates
  2. The idea: a tree of segments
  3. A recursive segment tree (sum): build, update, query
  4. Changing the operation: min / max / gcd
  5. An iterative (bottom-up) segment tree - shorter and faster
  6. Lazy propagation: updating a whole RANGE at once
  7. Pattern: counting with a segment tree (inversions)
  8. Choosing between prefix sums, Fenwick tree and segment tree
"""
import math

# =================================================================
# 1. THE PROBLEM
# =================================================================
# Array of n numbers, then a mix of q operations:
#   update(i, x)      -> set a[i] = x
#   query(l, r)       -> sum (or min, max, ...) of a[l..r]
#
#                     update    query
#   plain array       O(1)      O(n)
#   prefix sums       O(n)      O(1)     (rebuild after each update)
#   segment tree      O(log n)  O(log n)  <- both fast
#
# With n = q = 10^5, the first two need ~10^10 steps, the segment tree ~3 * 10^6.

# =================================================================
# 2. THE IDEA
# =================================================================
# Every node stores the answer for a SEGMENT of the array.
# The root covers [0, n-1]; each node splits its segment in half.
#
#   a = [5, 8, 6, 3]
#
#                 [0..3] = 22
#                /           \
#         [0..1] = 13      [2..3] = 9
#          /     \          /      \
#       [0]=5  [1]=8     [2]=6   [3]=3
#
# Any range [l..r] is covered by O(log n) nodes, e.g. [1..3] = [1] + [2..3].
# Updating a[i] changes only the nodes on the path from leaf i to the root.
# Store it like a heap: node k has children 2k and 2k+1 (root = 1).
# 4 * n slots are always enough.


# =================================================================
# 3. RECURSIVE SEGMENT TREE (sum)
# =================================================================
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        if self.n:
            self._build(arr, 1, 0, self.n - 1)

    def _build(self, arr, node, lo, hi):           # O(n)
        if lo == hi:
            self.tree[node] = arr[lo]
            return
        mid = (lo + hi) // 2
        self._build(arr, 2 * node, lo, mid)
        self._build(arr, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def update(self, i, value, node=1, lo=0, hi=None):    # O(log n)
        if hi is None:
            hi = self.n - 1
        if lo == hi:
            self.tree[node] = value
            return
        mid = (lo + hi) // 2
        if i <= mid:
            self.update(i, value, 2 * node, lo, mid)
        else:
            self.update(i, value, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, l, r, node=1, lo=0, hi=None):         # O(log n)
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:              # no overlap
            return 0                      # the "identity": adding 0 changes nothing
        if l <= lo and hi <= r:           # node segment fully inside [l, r]
            return self.tree[node]
        mid = (lo + hi) // 2              # partial overlap: ask both children
        return (self.query(l, r, 2 * node, lo, mid)
                + self.query(l, r, 2 * node + 1, mid + 1, hi))


print("=== 3. Recursive sum segment tree ===")
a = [5, 8, 6, 3, 2, 7, 2, 6]
st = SegmentTree(a)
print("a =", a)
print("sum[1..3] =", st.query(1, 3), "| sum[0..7] =", st.query(0, 7))
st.update(2, 10)
print("after a[2] = 10 -> sum[1..3] =", st.query(1, 3))


# =================================================================
# 4. OTHER OPERATIONS
# =================================================================
# Any ASSOCIATIVE operation works: combine(a, combine(b, c)) == combine(combine(a, b), c).
# You need: the combine function + an identity value for "no overlap".
#   sum -> (+, 0)    min -> (min, +inf)    max -> (max, -inf)    gcd -> (gcd, 0)
# The generic iterative version below takes them as parameters.


# =================================================================
# 5. ITERATIVE (BOTTOM-UP) SEGMENT TREE
# =================================================================
# Leaves live at tree[n .. 2n-1]; parents at tree[1 .. n-1]: parent(k) = k // 2.
# Only 2n slots, no recursion.
class IterSegTree:
    def __init__(self, arr, combine, identity):
        self.n = len(arr)
        self.f = combine
        self.e = identity
        self.t = [identity] * (2 * self.n)
        self.t[self.n:] = arr
        for k in range(self.n - 1, 0, -1):
            self.t[k] = combine(self.t[2 * k], self.t[2 * k + 1])

    def update(self, i, value):          # O(log n)
        k = i + self.n
        self.t[k] = value
        while k > 1:
            k //= 2
            self.t[k] = self.f(self.t[2 * k], self.t[2 * k + 1])

    def query(self, l, r):               # inclusive [l, r], O(log n)
        res_left, res_right = self.e, self.e
        l += self.n
        r += self.n + 1                  # make r exclusive
        while l < r:
            if l & 1:                    # l is a right child: take it, move right
                res_left = self.f(res_left, self.t[l])
                l += 1
            if r & 1:                    # r is exclusive: if it is odd, node r-1 is
                                         # a right child inside the range: take it
                r -= 1
                res_right = self.f(self.t[r], res_right)
            l //= 2
            r //= 2
        return self.f(res_left, res_right)


print("\n=== 4-5. Iterative tree with different operations ===")
for name, fn, e in [("sum", lambda x, y: x + y, 0), ("min", min, math.inf),
                    ("max", max, -math.inf), ("gcd", math.gcd, 0)]:
    t = IterSegTree([12, 18, 6, 9, 15, 4], fn, e)
    print(f"  {name}[1..4] of [12,18,6,9,15,4] = {t.query(1, 4)}")


# =================================================================
# 6. LAZY PROPAGATION: RANGE UPDATES
# =================================================================
# "Add v to every a[i] for i in [l, r]" would touch O(n) leaves.
# Instead: when a node's segment is fully inside [l, r], update the node's
# total and leave a NOTE (lazy[node] += v) saying "my children still owe v".
# The note is pushed down only when we later need to look inside that node.
# Range update and range query: both O(log n).
class LazySegTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)
        self._build(arr, 1, 0, self.n - 1)

    def _build(self, arr, node, lo, hi):
        if lo == hi:
            self.tree[node] = arr[lo]
            return
        mid = (lo + hi) // 2
        self._build(arr, 2 * node, lo, mid)
        self._build(arr, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _apply(self, node, lo, hi, v):     # add v to every element of the node
        self.tree[node] += v * (hi - lo + 1)
        self.lazy[node] += v

    def _push(self, node, lo, hi):         # hand the note down to the children
        if self.lazy[node]:
            mid = (lo + hi) // 2
            self._apply(2 * node, lo, mid, self.lazy[node])
            self._apply(2 * node + 1, mid + 1, hi, self.lazy[node])
            self.lazy[node] = 0

    def range_add(self, l, r, v, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            self._apply(node, lo, hi, v)
            return
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self.range_add(l, r, v, 2 * node, lo, mid)
        self.range_add(l, r, v, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, l, r, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return self.tree[node]
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        return self.query(l, r, 2 * node, lo, mid) + self.query(l, r, 2 * node + 1, mid + 1, hi)


print("\n=== 6. Lazy propagation ===")
lz = LazySegTree([1, 2, 3, 4, 5])
lz.range_add(1, 3, 10)                    # [1, 12, 13, 14, 5]
print("after +10 on [1..3]: sum[0..4] =", lz.query(0, 4), "| sum[2..2] =", lz.query(2, 2))


# =================================================================
# 7. COUNTING WITH A SEGMENT TREE: INVERSIONS
# =================================================================
# Inversions = pairs i < j with a[i] > a[j]. Walk left to right; keep a tree
# over VALUES where position v counts how many times v has been seen. For each
# x, the number of earlier values > x is one range query.
# Values can be large: "compress" them to ranks 0..k-1 first.
def count_inversions(arr):
    ranks = {v: i for i, v in enumerate(sorted(set(arr)))}
    t = IterSegTree([0] * len(ranks), lambda x, y: x + y, 0)
    total = 0
    for x in arr:
        r = ranks[x]
        if r + 1 < len(ranks):
            total += t.query(r + 1, len(ranks) - 1)     # earlier values bigger than x
        t.update(r, t.query(r, r) + 1)
    return total


print("\n=== 7. Inversions ===")
print("count_inversions([8, 4, 2, 1]) =", count_inversions([8, 4, 2, 1]),
      "| [3, 1, 2] =", count_inversions([3, 1, 2]))


# =================================================================
# 8. WHICH TOOL?
# =================================================================
#   range SUM, no updates                    -> prefix sums (O(1) query)
#   range MIN/MAX, no updates                -> sparse table (05_sparse_tables)
#   point update + prefix/range SUM          -> Fenwick tree (03_fenwick_trees), shorter code
#   point update + range MIN/MAX/GCD/...     -> segment tree
#   RANGE update + range query               -> segment tree with lazy propagation
#   "count smaller/larger before me"         -> Fenwick or segment tree over values
print("\nDone. Now open exercises.py!")