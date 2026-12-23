"""
FENWICK TREES - SOLUTIONS (look only after trying exercises.py!)
================================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. lowbit - in two's complement, -i flips every bit above the lowest 1,
#    so i & -i keeps only that lowest 1.
def lowbit(i):
    return i & -i


# 2. Fenwick tree - O(log n) per operation, 1-indexed.
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, i, v):
        while i <= self.n:
            self.tree[i] += v
            i += i & -i

    def prefix_sum(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def range_sum(self, l, r):
        return self.prefix_sum(r) - self.prefix_sum(l - 1)


# 3. NumArray - the tree only supports "add", so remember the current values
#    and add the difference. Array index i is tree position i + 1.
class NumArray:
    def __init__(self, nums):
        self.nums = list(nums)
        self.fw = Fenwick(len(nums))
        for i, x in enumerate(nums):
            self.fw.add(i + 1, x)

    def update(self, i, val):
        self.fw.add(i + 1, val - self.nums[i])
        self.nums[i] = val

    def sum_range(self, l, r):
        return self.fw.range_sum(l + 1, r + 1)


# ---------------- CORE ----------------

def _ranks(values):
    """Value -> 1-based rank (ties share a rank)."""
    return {v: i + 1 for i, v in enumerate(sorted(set(values)))}


# 4. Count smaller to the right - O(n log n). Walk right to left; the tree
#    holds counts of values already seen; "smaller" = prefix(rank - 1).
def count_smaller(nums):
    rank = _ranks(nums)
    fw = Fenwick(len(rank))
    out = []
    for x in reversed(nums):
        out.append(fw.prefix_sum(rank[x] - 1))
        fw.add(rank[x], 1)
    return out[::-1]


# 5. Inversions - O(n log n). Of the `seen` earlier values, prefix(rank(x))
#    are <= x, so the rest are > x.
def count_inversions(nums):
    rank = _ranks(nums)
    fw = Fenwick(len(rank))
    total = 0
    for seen, x in enumerate(nums):
        total += seen - fw.prefix_sum(rank[x])
        fw.add(rank[x], 1)
    return total


# 6. Range add + point query - a BIT over the DIFFERENCE array:
#    a[i] = d[1] + ... + d[i], and a range add touches only two d's.
class RangeAddPoint:
    def __init__(self, n):
        self.fw = Fenwick(n)

    def range_add(self, l, r, v):
        self.fw.add(l + 1, v)
        if r + 2 <= self.fw.n:
            self.fw.add(r + 2, -v)

    def get(self, i):
        return self.fw.prefix_sum(i + 1)


# 7. Count teams - O(n log n). Fix the middle soldier j (rank r, 1-based):
#      left_less    from the BIT, left_greater = j - left_less
#      right_less   = (r - 1) - left_less      (all smaller ratings, minus the left ones)
#      right_greater = (n - r) - left_greater
def count_teams(rating):
    n = len(rating)
    rank = _ranks(rating)
    fw = Fenwick(n)
    total = 0
    for j, x in enumerate(rating):
        r = rank[x]
        left_less = fw.prefix_sum(r - 1)
        left_greater = j - left_less
        right_less = (r - 1) - left_less
        right_greater = (n - r) - left_greater
        total += left_less * right_greater + left_greater * right_less
        fw.add(r, 1)
    return total


# 8. Reverse pairs - O(n log n). Compress values AND their doubles together,
#    so "how many earlier values are <= 2x" is one prefix query.
def reverse_pairs(nums):
    rank = _ranks(nums + [2 * x for x in nums])
    fw = Fenwick(len(rank))
    total = 0
    for seen, x in enumerate(nums):
        total += seen - fw.prefix_sum(rank[2 * x])   # earlier values > 2x
        fw.add(rank[x], 1)
    return total


# ---------------- CHALLENGE ----------------

# 9. Ordered multiset - value v lives at position v + 1.
#    kth by binary lifting: build the answer bit by bit from the top. Each
#    tree[pos + step] is exactly the count of the block right after pos.
class OrderedMultiset:
    def __init__(self, max_value):
        self.fw = Fenwick(max_value + 1)
        self.log = 1 << self.fw.n.bit_length()

    def add(self, x):
        self.fw.add(x + 1, 1)

    def remove(self, x):
        self.fw.add(x + 1, -1)

    def count_less(self, x):
        return self.fw.prefix_sum(x)          # positions 1..x = values 0..x-1

    def kth(self, k):
        pos, step = 0, self.log
        tree, n = self.fw.tree, self.fw.n
        while step:
            nxt = pos + step
            if nxt <= n and tree[nxt] < k:    # the answer lies beyond this block
                pos = nxt
                k -= tree[nxt]
            step >>= 1
        return pos                            # position pos + 1 -> value pos


# 10. 2D sums - 2D Fenwick tree + inclusion-exclusion. O(log R * log C).
class NumMatrix:
    def __init__(self, matrix):
        self.R, self.C = len(matrix), len(matrix[0])
        self.vals = [[0] * self.C for _ in range(self.R)]
        self.t = [[0] * (self.C + 1) for _ in range(self.R + 1)]
        for r in range(self.R):
            for c in range(self.C):
                self.update(r, c, matrix[r][c])

    def _add(self, r, c, v):
        i = r + 1
        while i <= self.R:
            j = c + 1
            while j <= self.C:
                self.t[i][j] += v
                j += j & -j
            i += i & -i

    def _prefix(self, r, c):                  # sum of rows 0..r-1, cols 0..c-1
        s, i = 0, r
        while i > 0:
            j = c
            while j > 0:
                s += self.t[i][j]
                j -= j & -j
            i -= i & -i
        return s

    def update(self, r, c, val):
        self._add(r, c, val - self.vals[r][c])
        self.vals[r][c] = val

    def sum_region(self, r1, c1, r2, c2):
        return (self._prefix(r2 + 1, c2 + 1) - self._prefix(r1, c2 + 1)
                - self._prefix(r2 + 1, c1) + self._prefix(r1, c1))


# 11. Range add + range sum with TWO Fenwick trees (1-indexed inside).
#     prefix(i) = i * B1(i) - B2(i), where a range add of v on [l, r] does:
#       B1: +v at l, -v at r+1       B2: +v*(l-1) at l, -v*r at r+1
class RangeAddRangeSum:
    def __init__(self, nums):
        n = len(nums)
        self.b1, self.b2 = Fenwick(n + 1), Fenwick(n + 1)
        for i, x in enumerate(nums):
            self.add(i, i, x)

    def _add1(self, l, r, v):                 # 1-indexed [l, r]
        self.b1.add(l, v)
        self.b1.add(r + 1, -v)
        self.b2.add(l, v * (l - 1))
        self.b2.add(r + 1, -v * r)

    def _prefix(self, i):                     # a[1] + ... + a[i]
        return self.b1.prefix_sum(i) * i - self.b2.prefix_sum(i)

    def add(self, l, r, v):
        self._add1(l + 1, r + 1, v)

    def sum(self, l, r):
        return self._prefix(r + 1) - self._prefix(l)


# 12. Queries on a permutation - O((n + m) log(n + m)).
#     Slots 1..n are empty "front" slots; value v starts at slot n + v.
#     The position of q = number of occupied slots before it. Moving q to the
#     front = clear its slot and occupy the next free front slot (n, n-1, ...).
def process_queries(queries, m):
    n = len(queries)
    fw = Fenwick(n + m)
    pos = {}
    for v in range(1, m + 1):
        pos[v] = n + v
        fw.add(n + v, 1)
    out = []
    for k, q in enumerate(queries):
        p = pos[q]
        out.append(fw.prefix_sum(p - 1))
        fw.add(p, -1)
        pos[q] = n - k                         # next free slot at the front
        fw.add(pos[q], 1)
    return out


if __name__ == "__main__":
    run_tests(TESTS, globals())