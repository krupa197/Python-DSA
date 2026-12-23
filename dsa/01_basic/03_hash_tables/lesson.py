"""
DSA LEVEL 1 - TOPIC 3: HASH TABLES
==================================
Run:  python lesson.py

Prerequisite: 01_arrays, 02_strings.

Contents
  1. The problem hash tables solve
  2. Hash functions
  3. Build a hash map from scratch (separate chaining + resizing)
  4. Open addressing (linear probing) in brief
  5. Python's dict and set: costs and rules
  6. Pattern: counting frequencies
  7. Pattern: "have I seen what I need?" (complement lookup)
  8. Pattern: grouping by a key (signature)
  9. Pattern: prefix sum + hash map
 10. Pattern: set for O(1) membership (longest consecutive sequence)
 11. Pattern: index map (first / last occurrence)
 12. How to recognize which pattern to use
"""
from collections import Counter, defaultdict

# =================================================================
# 1. THE PROBLEM
# =================================================================
# In an array, "is x in here?" costs O(n): you look at every element.
# A hash table answers it in O(1) on average, by computing WHERE x should
# live instead of searching for it.
#
#   key --hash()--> big integer --% capacity--> bucket index --> array slot
#
# That one idea turns many O(n^2) brute forces into O(n).

# =================================================================
# 2. HASH FUNCTIONS
# =================================================================
# A hash function turns a key into an integer. Good ones are:
#   - deterministic: the same key always gives the same number
#   - fast: O(length of the key)
#   - spread out: different keys rarely give the same bucket
# Two keys in the same bucket = a COLLISION. Collisions are normal; the
# table must handle them.
print("=== 2. Hashing ===")


def simple_string_hash(s, capacity):
    """Polynomial hash: like reading the string as a number in base 31."""
    h = 0
    for ch in s:
        h = h * 31 + ord(ch)
    return h % capacity


for word in ["cat", "act", "dog", "god"]:
    print(f"  simple_string_hash({word!r}, 8) = {simple_string_hash(word, 8)}")
# Note "cat" and "act" land in different buckets: order matters in this hash.
# A bad hash such as "sum of ord(ch)" would put ALL anagrams in one bucket.

print("  Python's built-in hash(42) =", hash(42))
# Only IMMUTABLE values are hashable: int, str, tuple, frozenset.
# A list can change after being stored, which would move its bucket -> not allowed.
try:
    hash([1, 2])
except TypeError as e:
    print("  hash([1, 2]) ->", type(e).__name__, "(lists are unhashable)")


# =================================================================
# 3. A HASH MAP FROM SCRATCH (separate chaining)
# =================================================================
# Each bucket holds a small list of (key, value) pairs.
# load factor = size / capacity. Keep it low (here <= 0.75) by doubling the
# capacity and re-inserting everything ("rehashing") when it gets too high.
# Short chains -> O(1) average for get / put / delete.
class HashMap:
    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        return hash(key) % len(self._buckets)

    def put(self, key, value):                 # O(1) average
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:                       # key exists -> update
                bucket[i] = (key, value)
                return
        bucket.append((key, value))            # new key
        self._size += 1
        if self._size / len(self._buckets) > 0.75:
            self._resize()

    def get(self, key, default=None):          # O(1) average
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def remove(self, key):                     # O(1) average
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return True
        return False

    def __contains__(self, key):
        return any(k == key for k, _ in self._buckets[self._index(key)])

    def __len__(self):
        return self._size

    def _resize(self):                         # O(n), but rare -> amortized O(1)
        old = self._buckets
        self._buckets = [[] for _ in range(2 * len(old))]
        self._size = 0
        for bucket in old:
            for k, v in bucket:
                self.put(k, v)

    def longest_chain(self):
        return max(len(b) for b in self._buckets)


print("\n=== 3. HashMap from scratch ===")
hm = HashMap()
for name, age in [("alice", 30), ("bob", 25), ("carol", 35)]:
    hm.put(name, age)
hm.put("bob", 26)                              # update
print("get bob:", hm.get("bob"), "| 'dave' in hm:", "dave" in hm, "| len:", len(hm))
hm.remove("alice")
print("after remove alice -> get:", hm.get("alice", "missing"), "| len:", len(hm))

big = HashMap()
for i in range(10_000):
    big.put(i, i * i)
print(f"10,000 keys -> {len(big._buckets)} buckets, longest chain = {big.longest_chain()}")
# The chains stay short, so lookups stay O(1) on average.
# Worst case (every key collides) is O(n), but good hashing makes it very unlikely.


# =================================================================
# 4. OPEN ADDRESSING (linear probing) - the other strategy
# =================================================================
# No chains: every slot holds at most one key. On a collision, try the next
# slot (i + 1, i + 2, ...) until a free one is found. Python's dict uses a
# smarter variant of this idea.
print("\n=== 4. Linear probing ===")
cap = 7
slots = [None] * cap
for key in [10, 3, 17, 24]:                    # all four keys hash to 3 (mod 7)
    i = key % cap
    while slots[i] is not None:
        i = (i + 1) % cap                      # probe the next slot
    slots[i] = key
print("slots:", slots)
# Deleting is tricky here (a hole would break later searches), so
# implementations mark deleted slots with a "tombstone" instead.


# =================================================================
# 5. PYTHON dict / set: COSTS AND RULES
# =================================================================
#   d[k], d[k] = v, k in d, del d[k]     O(1) average
#   s.add(x), x in s, s.remove(x)        O(1) average
#   iterating over a dict / set          O(n)
#   keys must be hashable (immutable)    -> use tuples, not lists
#   dicts keep insertion order (Python 3.7+); sets do NOT promise any order
# Useful variants:
#   Counter        -> counting, missing keys read as 0
#   defaultdict    -> missing keys get a default (list, int, set)


# =================================================================
# 6. PATTERN: COUNTING
# =================================================================
print("\n=== 6. Counting ===")
votes = ["red", "blue", "red", "green", "blue", "red"]
counts = {}
for v in votes:
    counts[v] = counts.get(v, 0) + 1
print("manual counts:", counts)
print("Counter      :", Counter(votes).most_common(2))


# First element that appears exactly once
def first_unique(nums):
    c = Counter(nums)                  # pass 1: count
    for x in nums:                     # pass 2: keep the original order
        if c[x] == 1:
            return x
    return None


print("first_unique([4,5,4,6,5]) =", first_unique([4, 5, 4, 6, 5]))


# =================================================================
# 7. PATTERN: COMPLEMENT LOOKUP ("have I seen what I need?")
# =================================================================
# For each element, compute what it NEEDS (target - x) and ask the map.
# Store each element only AFTER checking, so it can't pair with itself.
print("\n=== 7. Complement lookup ===")


def two_sum(nums, target):
    seen = {}                          # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


print("two_sum([3,2,4], 6) =", two_sum([3, 2, 4], 6))


# Count pairs with difference k
def count_pairs_with_diff(nums, k):
    c = Counter(nums)
    if k == 0:
        return sum(1 for v in c.values() if v > 1)
    return sum(1 for x in c if x + k in c)


print("count_pairs_with_diff([3,1,4,1,5], 2) =", count_pairs_with_diff([3, 1, 4, 1, 5], 2))


# =================================================================
# 8. PATTERN: GROUPING BY A KEY
# =================================================================
# Design a key so that items that "belong together" get the SAME key.
print("\n=== 8. Grouping ===")
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = defaultdict(list)
for w in words:
    by_letter[w[0]].append(w)
print("by first letter:", dict(by_letter))

# Points on the same horizontal line share their y value
points = [(1, 2), (3, 2), (5, 7), (0, 7), (2, 9)]
rows = defaultdict(list)
for x, y in points:
    rows[y].append(x)
print("points per row:", dict(rows))


# =================================================================
# 9. PATTERN: PREFIX SUM + HASH MAP
# =================================================================
# Covered in 01_arrays. Here is a new variant: the LONGEST subarray with sum k.
# Store the FIRST index where each prefix sum appears (earliest = longest).
print("\n=== 9. Prefix sum + map ===")


def longest_subarray_sum_k(nums, k):
    first_index = {0: -1}              # prefix sum 0 "happens" before index 0
    running = best = 0
    for i, x in enumerate(nums):
        running += x
        if running - k in first_index:
            best = max(best, i - first_index[running - k])
        if running not in first_index:  # keep only the FIRST occurrence
            first_index[running] = i
    return best


print("longest_subarray_sum_k([1,-1,5,-2,3], 3) =", longest_subarray_sum_k([1, -1, 5, -2, 3], 3))


# =================================================================
# 10. PATTERN: SET MEMBERSHIP - longest consecutive sequence
# =================================================================
# Sorting would be O(n log n). With a set: only START counting from x when
# x - 1 is missing (x is the start of a run). Each number is visited at most
# twice -> O(n).
print("\n=== 10. Longest consecutive ===")


def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:             # x starts a run
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best


print("longest_consecutive([100,4,200,1,3,2]) =", longest_consecutive([100, 4, 200, 1, 3, 2]))


# =================================================================
# 11. PATTERN: INDEX MAP
# =================================================================
# Remember where things were: last index, first index, or all indexes.
print("\n=== 11. Index map ===")


def contains_nearby_duplicate(nums, k):
    """Are there i != j with nums[i] == nums[j] and |i - j| <= k?"""
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False


print("nearby duplicate [1,2,3,1], k=3:", contains_nearby_duplicate([1, 2, 3, 1], 3))
print("nearby duplicate [1,2,3,1], k=2:", contains_nearby_duplicate([1, 2, 3, 1], 2))


# =================================================================
# 12. WHICH PATTERN?
# =================================================================
#   "how many times", "most frequent", "unique"   -> Counter
#   "pair that sums to", "complement"             -> dict of seen values
#   "group", "categorize", "same ___"             -> dict: key -> list
#   "subarray sum equals k" (with negatives)      -> prefix sum + dict
#   "exists?", "consecutive", "visited"           -> set
#   "distance between equal elements"             -> dict: value -> index
#   Brute force has a nested loop that SEARCHES?   -> replace the search with a dict
print("\nDone. Now open exercises.py!")