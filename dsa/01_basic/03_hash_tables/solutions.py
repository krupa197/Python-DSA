"""
HASH TABLES - SOLUTIONS (look only after trying exercises.py!)
==============================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import Counter, defaultdict

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Contains duplicate - O(n) time, O(n) space.
#    Brute force is O(n^2). The set replaces the inner "search" loop.
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


# 2. Intersection - O(n + m) for the sets, plus sorting the result.
def intersection(a, b):
    return sorted(set(a) & set(b))


# 3. Most frequent - O(n). Build the counts yourself, then pick the max key.
def most_frequent(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    return max(counts, key=counts.get)


# ---------------- CORE ----------------

# 4. Two Sum - O(n). Look up the complement BEFORE storing x,
#    so an element never pairs with itself (see the [3, 3] test).
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


# 5. Isomorphic - O(n). The mapping must work in BOTH directions:
#    "badc" -> "baba" maps b->b, a->a, d->b ... but b and d can't both map to b.
def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
            return False
        s_to_t[a] = b
        t_to_s[b] = a
    return True


# 6. Word pattern - O(n). The same two-dict idea, with words instead of characters.
def word_pattern(pattern, sentence):
    words = sentence.split()
    if len(words) != len(pattern):
        return False
    p_to_w, w_to_p = {}, {}
    for p, w in zip(pattern, words):
        if p_to_w.get(p, w) != w or w_to_p.get(w, p) != p:
            return False
        p_to_w[p] = w
        w_to_p[w] = p
    return True


# 7. Top k frequent - O(n) with bucket sort.
#    A count can be at most n, so buckets[c] holds the values seen exactly c times.
#    Walk from the highest count down until k values are collected.
def top_k_frequent(nums, k):
    counts = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for value, c in counts.items():
        buckets[c].append(value)
    result = []
    for c in range(len(buckets) - 1, 0, -1):
        for value in buckets[c]:
            result.append(value)
            if len(result) == k:
                return sorted(result)
    return sorted(result)


# 8. Longest consecutive - O(n).
#    Only start counting at the START of a run (x - 1 missing), so every
#    number is walked over at most once by the inner loop.
def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best


# ---------------- CHALLENGE ----------------

# 9. Longest subarray with sum k - O(n).
#    A subarray (i, j] sums to k when prefix[j] - k == prefix[i].
#    Keep the EARLIEST index of each prefix: earlier start = longer subarray.
#    {0: -1} handles subarrays that start at index 0.
def longest_subarray_sum_k(nums, k):
    first_index = {0: -1}
    running = best = 0
    for i, x in enumerate(nums):
        running += x
        if running - k in first_index:
            best = max(best, i - first_index[running - k])
        if running not in first_index:
            first_index[running] = i
    return best


# 10. Four sum count - O(n^2) time, O(n^2) space ("meet in the middle").
#     Count every a+b. For every c+d, the matching a+b must equal -(c+d).
def four_sum_count(a, b, c, d):
    ab = Counter(x + y for x in a for y in b)
    return sum(ab[-(x + y)] for x in c for y in d)


# 11. Subarrays divisible by k - O(n).
#     Two prefixes with the same remainder enclose a sum divisible by k.
#     Start with remainder 0 seen once (the empty prefix).
def subarrays_div_by_k(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    running = count = 0
    for x in nums:
        running = (running + x) % k
        count += seen[running]
        seen[running] += 1
    return count


# 12. Hash map from scratch - O(1) average per operation (separate chaining).
#     Only lists are used. 1009 is prime, which spreads integer keys well.
class MyHashMap:
    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]

    def _bucket(self, key):
        return self.buckets[key % self.size]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value            # update in place
                return
        bucket.append([key, value])

    def get(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key):
        bucket = self._bucket(key)
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return


if __name__ == "__main__":
    run_tests(TESTS, globals())