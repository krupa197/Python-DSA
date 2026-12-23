"""
HASH TABLES - EXERCISES
=======================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
For every problem, FIRST write the brute force in your head (usually a nested
loop), then ask: "which search can a dict or set do in O(1)?"

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Does any value appear at least twice?
#    contains_duplicate([1, 2, 3, 1]) -> True
#    Target: O(n).
#    Hint 1: brute force compares every pair, O(n^2).
#    Hint 2: a set remembers what you have already seen.
def contains_duplicate(nums):
    raise NotImplementedError


# 2. Values that appear in BOTH lists, each listed once, in sorted order.
#    intersection([1, 2, 2, 1], [2, 2]) -> [2]
#    Hint 1: set(a) & set(b).
#    Hint 2: then sort the result.
def intersection(a, b):
    raise NotImplementedError


# 3. Return the most frequent element (the answer is unique in the tests).
#    most_frequent([1, 3, 3, 2, 3, 1]) -> 3
#    Do it WITHOUT Counter first: build the count dict yourself.
#    Hint 1: counts[x] = counts.get(x, 0) + 1
#    Hint 2: max(counts, key=counts.get)
def most_frequent(nums):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Two Sum: indexes [i, j] (i < j) of two numbers adding to target.
#    The list is NOT sorted. Exactly one answer exists.
#    two_sum([3, 2, 4], 6) -> [1, 2]
#    Target: O(n).
#    Hint 1: for each x you need target - x. Where could you look it up fast?
#    Hint 2: check the dict BEFORE inserting x, so x can't pair with itself.
def two_sum(nums, target):
    raise NotImplementedError


# 5. Isomorphic strings: can every character of s be replaced to get t?
#    Each char must map to exactly one char, and no two chars to the same one.
#    is_isomorphic("egg", "add") -> True     is_isomorphic("badc", "baba") -> False
#    Hint 1: one dict s->t is not enough. Try "badc"/"baba".
#    Hint 2: keep TWO dicts (s->t and t->s) and check both directions.
def is_isomorphic(s, t):
    raise NotImplementedError


# 6. Word pattern: does the sentence follow the pattern?
#    word_pattern("abba", "dog cat cat dog") -> True
#    word_pattern("abba", "dog dog dog dog") -> False
#    Hint 1: it is problem 5 again, with words instead of characters.
#    Hint 2: different numbers of letters and words -> False.
def word_pattern(pattern, sentence):
    raise NotImplementedError


# 7. The k most frequent elements, returned SORTED by value.
#    top_k_frequent([1, 1, 1, 2, 2, 3], 2) -> [1, 2]
#    Target: O(n log n) is fine; O(n) is possible with "bucket sort".
#    Hint 1: count first.
#    Hint 2 (O(n)): make buckets[c] = list of values with count c, then walk
#            the buckets from the highest count down.
def top_k_frequent(nums, k):
    raise NotImplementedError


# 8. Length of the longest run of consecutive integers (any order in the input).
#    longest_consecutive([100, 4, 200, 1, 3, 2]) -> 4   (1, 2, 3, 4)
#    Target: O(n) - no sorting!
#    Hint 1: put everything in a set.
#    Hint 2: only start counting at x if x - 1 is NOT in the set.
def longest_consecutive(nums):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Longest subarray whose sum is exactly k (negatives allowed). Return its length.
#    longest_subarray_sum_k([1, -1, 5, -2, 3], 3) -> 4    ([1, -1, 5, -2])
#    Target: O(n).
#    Hint 1: sum(i+1..j) = prefix[j] - prefix[i].
#    Hint 2: store the FIRST index of every prefix sum; start with {0: -1}.
def longest_subarray_sum_k(nums, k):
    raise NotImplementedError


# 10. Count tuples (i, j, k, l) with a[i] + b[j] + c[k] + d[l] == 0.
#     All four lists have length n.
#     four_sum_count([1,2], [-2,-1], [-1,2], [0,2]) -> 2
#     Target: O(n^2)  (brute force is O(n^4)).
#     Hint 1: split it into two halves: (a + b) and (c + d).
#     Hint 2: count every a+b sum in a dict, then for each c+d look up -(c+d).
def four_sum_count(a, b, c, d):
    raise NotImplementedError


# 11. Count subarrays whose sum is divisible by k.
#     subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5) -> 7
#     Target: O(n).
#     Hint 1: sum(i+1..j) % k == 0  <=>  prefix[i] % k == prefix[j] % k.
#     Hint 2: count how often each remainder has appeared. Python's % is never
#             negative for positive k, so -2 % 5 == 3 already works.
def subarrays_div_by_k(nums, k):
    raise NotImplementedError


# 12. Build your own hash map (no dict or set allowed inside!).
#     Keys and values are non-negative integers.
#       put(key, value)   insert or update
#       get(key)          the value, or -1 if missing
#       remove(key)       delete if present
#     Hint 1: a list of buckets; bucket index = key % number_of_buckets.
#     Hint 2: each bucket is a list of [key, value] pairs (separate chaining).
class MyHashMap:
    def __init__(self):
        pass

    def put(self, key, value):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def remove(self, key):
        raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _hashmap_basic(cls):
    m = cls()
    m.put(1, 1)
    m.put(2, 2)
    out = [m.get(1), m.get(3)]
    m.put(2, 1)
    out.append(m.get(2))
    m.remove(2)
    out.append(m.get(2))
    return out


def _hashmap_many(cls):
    m = cls()
    for i in range(2000):
        m.put(i, i * 2)
    for i in range(0, 2000, 2):
        m.remove(i)
    return [m.get(10), m.get(11), m.get(1999), m.get(5000)]


TESTS = {
    "contains_duplicate": [
        ("[1,2,3,1]", lambda f: f([1, 2, 3, 1]), True),
        ("[1,2,3,4]", lambda f: f([1, 2, 3, 4]), False),
        ("[]", lambda f: f([]), False),
    ],
    "intersection": [
        ("[1,2,2,1],[2,2]", lambda f: f([1, 2, 2, 1], [2, 2]), [2]),
        ("[4,9,5],[9,4,9,8,4]", lambda f: f([4, 9, 5], [9, 4, 9, 8, 4]), [4, 9]),
        ("no overlap", lambda f: f([1], [2]), []),
    ],
    "most_frequent": [
        ("[1,3,3,2,3,1]", lambda f: f([1, 3, 3, 2, 3, 1]), 3),
        ("[7]", lambda f: f([7]), 7),
        ("[-1,-1,2]", lambda f: f([-1, -1, 2]), -1),
    ],
    "two_sum": [
        ("[2,7,11,15], 9", lambda f: f([2, 7, 11, 15], 9), [0, 1]),
        ("[3,2,4], 6", lambda f: f([3, 2, 4], 6), [1, 2]),
        ("[3,3], 6", lambda f: f([3, 3], 6), [0, 1]),
    ],
    "is_isomorphic": [
        ("egg/add", lambda f: f("egg", "add"), True),
        ("foo/bar", lambda f: f("foo", "bar"), False),
        ("paper/title", lambda f: f("paper", "title"), True),
        ("badc/baba", lambda f: f("badc", "baba"), False),
    ],
    "word_pattern": [
        ("abba / dog cat cat dog", lambda f: f("abba", "dog cat cat dog"), True),
        ("abba / dog cat cat fish", lambda f: f("abba", "dog cat cat fish"), False),
        ("abba / dog dog dog dog", lambda f: f("abba", "dog dog dog dog"), False),
        ("aaa / a a a a", lambda f: f("aaa", "a a a a"), False),
    ],
    "top_k_frequent": [
        ("[1,1,1,2,2,3], 2", lambda f: f([1, 1, 1, 2, 2, 3], 2), [1, 2]),
        ("[1], 1", lambda f: f([1], 1), [1]),
        ("[4,4,5,5,5,6,7,7,7,7], 2", lambda f: f([4, 4, 5, 5, 5, 6, 7, 7, 7, 7], 2), [5, 7]),
    ],
    "longest_consecutive": [
        ("[100,4,200,1,3,2]", lambda f: f([100, 4, 200, 1, 3, 2]), 4),
        ("[0,3,7,2,5,8,4,6,0,1]", lambda f: f([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9),
        ("[]", lambda f: f([]), 0),
    ],
    "longest_subarray_sum_k": [
        ("[1,-1,5,-2,3], 3", lambda f: f([1, -1, 5, -2, 3], 3), 4),
        ("[-2,-1,2,1], 1", lambda f: f([-2, -1, 2, 1], 1), 2),
        ("[1,2,3], 7", lambda f: f([1, 2, 3], 7), 0),
    ],
    "four_sum_count": [
        ("example", lambda f: f([1, 2], [-2, -1], [-1, 2], [0, 2]), 2),
        ("zeros", lambda f: f([0], [0], [0], [0]), 1),
    ],
    "subarrays_div_by_k": [
        ("[4,5,0,-2,-3,1], 5", lambda f: f([4, 5, 0, -2, -3, 1], 5), 7),
        ("[5], 9", lambda f: f([5], 9), 0),
    ],
    "MyHashMap": [
        ("put/get/update/remove", _hashmap_basic, [1, -1, 1, -1]),
        ("2000 keys", _hashmap_many, [-1, 22, 3998, -1]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())