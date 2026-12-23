"""
SEGMENT TREES - SOLUTIONS (look only after trying exercises.py!)
================================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
import bisect
import math

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


class Seg:
    """Generic iterative segment tree, padded to a power of two.
    f = associative combine, e = identity. query(l, r) is inclusive.
    Padding keeps the leaves in order, so non-commutative f works too."""

    def __init__(self, n, f, e, arr=None):
        size = 1
        while size < max(n, 1):
            size *= 2
        self.size, self.f, self.e = size, f, e
        self.t = [e] * (2 * size)
        if arr:
            self.t[size:size + len(arr)] = arr
        for k in range(size - 1, 0, -1):
            self.t[k] = f(self.t[2 * k], self.t[2 * k + 1])

    def set(self, i, v):                     # O(log n)
        k = i + self.size
        self.t[k] = v
        k //= 2
        while k:
            self.t[k] = self.f(self.t[2 * k], self.t[2 * k + 1])
            k //= 2

    def get(self, i):
        return self.t[i + self.size]

    def query(self, l, r):                   # O(log n)
        if l > r:
            return self.e
        left = right = self.e
        l += self.size
        r += self.size + 1
        while l < r:
            if l & 1:
                left = self.f(left, self.t[l])
                l += 1
            if r & 1:
                r -= 1
                right = self.f(self.t[r], right)
            l //= 2
            r //= 2
        return self.f(left, right)


def _add(a, b):
    return a + b


# ---------------- WARM-UP ----------------

# 1. Range sum + point update - both O(log n).
class NumArray:
    def __init__(self, nums):
        self.seg = Seg(len(nums), _add, 0, nums)

    def update(self, i, val):
        self.seg.set(i, val)

    def sum_range(self, l, r):
        return self.seg.query(l, r)


# 2. Range min - same tree, combine = min, identity = +inf
#    (0 would wrongly win every comparison).
class RangeMin:
    def __init__(self, nums):
        self.seg = Seg(len(nums), min, math.inf, nums)

    def update(self, i, val):
        self.seg.set(i, val)

    def query_min(self, l, r):
        return self.seg.query(l, r)


# 3. Layout of the (unpadded) iterative tree - O(n).
def tree_layout(nums):
    n = len(nums)
    t = [0] * (2 * n)
    t[n:] = nums
    for k in range(n - 1, 0, -1):
        t[k] = t[2 * k] + t[2 * k + 1]
    return t[1:]


# ---------------- CORE ----------------

def _ranks(values):
    return {v: i for i, v in enumerate(sorted(set(values)))}


# 4. Count smaller to the right - O(n log n).
#    Right to left: the tree holds counts of values already seen (to the right).
def count_smaller(nums):
    rank = _ranks(nums)
    seg = Seg(len(rank), _add, 0)
    out = []
    for x in reversed(nums):
        r = rank[x]
        out.append(seg.query(0, r - 1))      # strictly smaller values
        seg.set(r, seg.get(r) + 1)
    return out[::-1]


# 5. Inversions - O(n log n). Left to right, count earlier values > x.
def count_inversions(nums):
    rank = _ranks(nums)
    k = len(rank)
    seg = Seg(k, _add, 0)
    total = 0
    for x in nums:
        r = rank[x]
        total += seg.query(r + 1, k - 1)
        seg.set(r, seg.get(r) + 1)
    return total


# 6. Range add + range sum - lazy propagation, O(log n) each.
class RangeAddSum:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, a, node, lo, hi):
        if lo == hi:
            self.tree[node] = a[lo]
            return
        mid = (lo + hi) // 2
        self._build(a, 2 * node, lo, mid)
        self._build(a, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _apply(self, node, lo, hi, v):
        self.tree[node] += v * (hi - lo + 1)
        self.lazy[node] += v

    def _push(self, node, lo, hi):
        if self.lazy[node]:
            mid = (lo + hi) // 2
            self._apply(2 * node, lo, mid, self.lazy[node])
            self._apply(2 * node + 1, mid + 1, hi, self.lazy[node])
            self.lazy[node] = 0

    def add(self, l, r, v, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:              # fully covered: leave a note
            self._apply(node, lo, hi, v)
            return
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self.add(l, r, v, 2 * node, lo, mid)
        self.add(l, r, v, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def sum(self, l, r, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return self.tree[node]
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        return self.sum(l, r, 2 * node, lo, mid) + self.sum(l, r, 2 * node + 1, mid + 1, hi)


# 7. LIS - O(n log n). best ending at value x = 1 + max best over values < x.
#    Querying ranks STRICTLY below x makes the subsequence strictly increasing.
def lis_length(nums):
    rank = _ranks(nums)
    seg = Seg(len(rank), max, 0)
    for x in nums:
        r = rank[x]
        best = seg.query(0, r - 1) + 1
        if best > seg.get(r):
            seg.set(r, best)
    return seg.query(0, len(rank) - 1) if nums else 0


# 8. Flight bookings - O(n + b) with a difference array: each booking is two
#    marks, and one prefix-sum pass turns marks into totals.
def corp_flight_bookings(bookings, n):
    diff = [0] * (n + 1)
    for first, last, seats in bookings:
        diff[first - 1] += seats
        diff[last] -= seats
    out, running = [], 0
    for i in range(n):
        running += diff[i]
        out.append(running)
    return out


# ---------------- CHALLENGE ----------------

# 9. Max subarray in a range - each node stores (total, prefix, suffix, best).
#    The combine is NOT commutative (left must stay left), which the padded
#    tree with separate left/right accumulators respects. None = identity.
def _sub_combine(a, b):
    if a is None:
        return b
    if b is None:
        return a
    total = a[0] + b[0]
    prefix = max(a[1], a[0] + b[1])
    suffix = max(b[2], b[0] + a[2])
    best = max(a[3], b[3], a[2] + b[1])
    return (total, prefix, suffix, best)


class MaxSubarrayTree:
    def __init__(self, nums):
        self.seg = Seg(len(nums), _sub_combine, None, [(x, x, x, x) for x in nums])

    def update(self, i, val):
        self.seg.set(i, (val, val, val, val))

    def query(self, l, r):
        return self.seg.query(l, r)[3]


# 10. Falling squares - coordinate compression + lazy "raise to at least h"
#     (chmax). Range max query and range chmax are both O(log n).
def falling_squares(positions):
    coords = sorted({x for left, side in positions for x in (left, left + side - 1)})
    idx = {x: i for i, x in enumerate(coords)}
    m = len(coords)
    tree = [0] * (4 * m)
    lazy = [0] * (4 * m)

    def apply(node, h):
        tree[node] = max(tree[node], h)
        lazy[node] = max(lazy[node], h)

    def push(node):
        if lazy[node]:
            apply(2 * node, lazy[node])
            apply(2 * node + 1, lazy[node])
            lazy[node] = 0

    def update(node, lo, hi, l, r, h):
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            apply(node, h)
            return
        push(node)
        mid = (lo + hi) // 2
        update(2 * node, lo, mid, l, r, h)
        update(2 * node + 1, mid + 1, hi, l, r, h)
        tree[node] = max(tree[2 * node], tree[2 * node + 1])

    def query(node, lo, hi, l, r):
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return tree[node]
        push(node)
        mid = (lo + hi) // 2
        return max(query(2 * node, lo, mid, l, r), query(2 * node + 1, mid + 1, hi, l, r))

    out, best = [], 0
    for left, side in positions:
        l, r = idx[left], idx[left + side - 1]
        h = side + query(1, 0, m - 1, l, r)  # land on the tallest thing below
        update(1, 0, m - 1, l, r, h)
        best = max(best, h)
        out.append(best)
    return out


# 11. Count range sums - O(n log n).
#     For each prefix p, count EARLIER prefixes q in [p - upper, p - lower]
#     with a count tree over the compressed prefix values.
def count_range_sum(nums, lower, upper):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    vals = sorted(set(prefix))
    rank = {v: i for i, v in enumerate(vals)}
    seg = Seg(len(vals), _add, 0)
    seg.set(rank[0], 1)                      # the empty prefix
    total = 0
    for p in prefix[1:]:
        lo = bisect.bisect_left(vals, p - upper)
        hi = bisect.bisect_right(vals, p - lower) - 1
        total += seg.query(lo, hi)
        r = rank[p]
        seg.set(r, seg.get(r) + 1)
    return total


# 12. k-th smallest - a count tree over the values. Walk down from the root:
#     if the left child holds >= k values the answer is there, otherwise skip
#     them (k -= left count) and go right. O(log max_value).
class KthTracker:
    def __init__(self, max_value):
        self.seg = Seg(max_value + 1, _add, 0)

    def add(self, x):
        self.seg.set(x, self.seg.get(x) + 1)

    def remove(self, x):
        self.seg.set(x, self.seg.get(x) - 1)

    def kth(self, k):
        t, size = self.seg.t, self.seg.size
        node = 1
        while node < size:
            if t[2 * node] >= k:
                node = 2 * node
            else:
                k -= t[2 * node]
                node = 2 * node + 1
        return node - size


if __name__ == "__main__":
    run_tests(TESTS, globals())