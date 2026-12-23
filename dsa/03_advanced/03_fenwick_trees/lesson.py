"""
DSA LEVEL 3 - TOPIC 3: FENWICK TREES (BINARY INDEXED TREES, BIT)
================================================================
Run:  python lesson.py

Prerequisite: 01_arrays (prefix sums), 02_segment_trees.

Contents
  1. Why another tree? (same job as a sum segment tree, 10 lines of code)
  2. The key trick: lowbit(i) = i & -i
  3. A Fenwick tree from scratch: add, prefix_sum, range_sum
  4. Building in O(n)
  5. Pattern: counting inversions / "how many smaller before me"
  6. Pattern: range update + point query (difference array inside a BIT)
  7. Pattern: binary search on a Fenwick tree (k-th element)
  8. 2D Fenwick tree
  9. Fenwick or segment tree?
"""

# =================================================================
# 1. WHY?
# =================================================================
# Point update + prefix sum, both O(log n), like a segment tree.
# But: n + 1 slots instead of 2n-4n, no recursion, about 10 lines of code.
# Limitation: it needs an INVERTIBLE operation (sum, xor) to get range
# answers as prefix(r) - prefix(l - 1). Range MIN/MAX don't fit easily.

# =================================================================
# 2. LOWBIT
# =================================================================
# Fenwick trees are 1-INDEXED. tree[i] stores the sum of a block of
# length lowbit(i) ENDING at i, where lowbit(i) = the lowest set bit of i:
#
#   i (binary)   lowbit   tree[i] covers
#   1  (0001)      1      a[1]
#   2  (0010)      2      a[1..2]
#   3  (0011)      1      a[3]
#   4  (0100)      4      a[1..4]
#   6  (0110)      2      a[5..6]
#   8  (1000)      8      a[1..8]
#
# In Python, i & -i gives lowbit (two's complement trick).
#   prefix_sum(i): add tree[i], then i -= lowbit(i)  (jump to the block before)
#   add(i, v):     tree[i] += v, then i += lowbit(i) (jump to the next block covering i)
# Each loop removes or carries a bit, so at most log2(n) steps.
print("=== 2. lowbit ===")
for i in [1, 2, 3, 4, 6, 8, 12]:
    lb = i & -i
    print(f"  i={i:>2} ({i:04b})  lowbit={lb}  covers a[{i - lb + 1}..{i}]")


# =================================================================
# 3. FENWICK TREE FROM SCRATCH
# =================================================================
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)          # index 0 unused

    def add(self, i, v):                   # a[i] += v, 1-indexed, O(log n)
        while i <= self.n:
            self.tree[i] += v
            i += i & -i

    def prefix_sum(self, i):               # a[1] + ... + a[i], O(log n)
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def range_sum(self, l, r):             # a[l] + ... + a[r]
        return self.prefix_sum(r) - self.prefix_sum(l - 1)


print("\n=== 3. Fenwick tree ===")
a = [5, 8, 6, 3, 2, 7, 2, 6]               # a[1..8] in 1-indexed terms
fw = Fenwick(len(a))
for i, x in enumerate(a, 1):
    fw.add(i, x)
print("a =", a)
print("prefix_sum(4) =", fw.prefix_sum(4), "| range_sum(2, 4) =", fw.range_sum(2, 4))
fw.add(3, 4)                               # a[3]: 6 -> 10   (add the DIFFERENCE)
print("after a[3] += 4 -> range_sum(2, 4) =", fw.range_sum(2, 4))
# To SET a[i] = x, keep a copy of the array and add (x - old).


# =================================================================
# 4. O(n) BUILD
# =================================================================
# Put each value in place, then push it to its parent block once.
def build(arr):
    n = len(arr)
    tree = [0] + list(arr)
    for i in range(1, n + 1):
        parent = i + (i & -i)
        if parent <= n:
            tree[parent] += tree[i]
    fw = Fenwick(n)
    fw.tree = tree
    return fw


print("\n=== 4. O(n) build ===")
fb = build(a)
expected = a[1] + a[2] + a[3]              # 1-indexed a[2..4] = Python a[1..3]
print("range_sum(2, 4) =", fb.range_sum(2, 4), "| expected:", expected,
      "| tree array:", fb.tree[1:])


# =================================================================
# 5. COUNTING: INVERSIONS
# =================================================================
# Same idea as with the segment tree: a BIT over value ranks.
def count_inversions(arr):
    rank = {v: i + 1 for i, v in enumerate(sorted(set(arr)))}   # 1-indexed ranks
    fw = Fenwick(len(rank))
    total = 0
    for seen, x in enumerate(arr):
        total += seen - fw.prefix_sum(rank[x])    # earlier values > x
        fw.add(rank[x], 1)
    return total


print("\n=== 5. Inversions ===")
print("count_inversions([8, 4, 2, 1]) =", count_inversions([8, 4, 2, 1]),
      "| [3, 1, 2] =", count_inversions([3, 1, 2]))


# =================================================================
# 6. RANGE UPDATE + POINT QUERY
# =================================================================
# Store the DIFFERENCE array d in the BIT: a[i] = d[1] + ... + d[i].
# "add v to a[l..r]" = d[l] += v, d[r+1] -= v   -> two point updates
# "what is a[i]?"    = prefix_sum(i)              -> one query
print("\n=== 6. Range update, point query ===")
def range_add(fw, l, r, v):
    fw.add(l, v)
    if r + 1 <= fw.n:                      # past the end: nothing to cancel
        fw.add(r + 1, -v)


d = Fenwick(6)                             # a starts as all zeros
range_add(d, 2, 4, 5)                      # +5 on a[2..4]
range_add(d, 3, 6, 1)                      # +1 on a[3..6]
print("a[1..6] =", [d.prefix_sum(i) for i in range(1, 7)], "(expected [0, 5, 6, 6, 1, 1])")


# =================================================================
# 7. BINARY SEARCH ON A FENWICK TREE: k-th ELEMENT
# =================================================================
# With counts stored per value, find the smallest value whose prefix count
# reaches k. Walk down powers of two: O(log n) instead of O(log^2 n).
def kth(fw, k):
    pos = 0
    step = 1 << fw.n.bit_length()
    while step:
        nxt = pos + step
        if nxt <= fw.n and fw.tree[nxt] < k:
            pos = nxt
            k -= fw.tree[nxt]
        step >>= 1
    return pos + 1


print("\n=== 7. k-th smallest ===")
counts = Fenwick(10)
for v in [7, 3, 3, 9, 1]:
    counts.add(v, 1)
print("values {1, 3, 3, 7, 9}: kth(1..5) =", [kth(counts, k) for k in range(1, 6)])


# =================================================================
# 8. 2D FENWICK TREE
# =================================================================
# Same loops, nested: point update and rectangle sum in O(log n * log m).
class Fenwick2D:
    def __init__(self, n, m):
        self.n, self.m = n, m
        self.t = [[0] * (m + 1) for _ in range(n + 1)]

    def add(self, r, c, v):
        i = r
        while i <= self.n:
            j = c
            while j <= self.m:
                self.t[i][j] += v
                j += j & -j
            i += i & -i

    def prefix(self, r, c):
        s, i = 0, r
        while i > 0:
            j = c
            while j > 0:
                s += self.t[i][j]
                j -= j & -j
            i -= i & -i
        return s

    def rect(self, r1, c1, r2, c2):        # inclusion-exclusion
        return (self.prefix(r2, c2) - self.prefix(r1 - 1, c2)
                - self.prefix(r2, c1 - 1) + self.prefix(r1 - 1, c1 - 1))


print("\n=== 8. 2D Fenwick ===")
f2 = Fenwick2D(3, 3)
for r in range(1, 4):
    for c in range(1, 4):
        f2.add(r, c, r * c)                # grid value = r * c
print("sum of rows 2..3, cols 2..3 =", f2.rect(2, 2, 3, 3), "(4 + 6 + 6 + 9)")


# =================================================================
# 9. FENWICK OR SEGMENT TREE?
# =================================================================
#   point update + prefix / range SUM (or XOR)   -> Fenwick (short, fast)
#   counting "smaller before / after me"         -> Fenwick over ranks
#   range add + point query                      -> Fenwick on the difference array
#   range MIN / MAX / GCD with updates           -> segment tree
#   range update + range MIN/MAX                 -> segment tree with lazy propagation
#   no updates at all                            -> plain prefix sums
print("\nDone. Now open exercises.py!")