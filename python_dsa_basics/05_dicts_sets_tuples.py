"""
LESSON 05 - Dictionaries, Sets and Tuples
=========================================
Run:  python 05_dicts_sets_tuples.py

dict and set are HASH TABLES: lookup, insert and delete are O(1) on average.
Turning an O(n) "search the list" into an O(1) "look it up in a dict/set"
is the single most common DSA optimization.
"""

# ---------------------------------------------------------------
# 1. DICTIONARIES - key -> value
# ---------------------------------------------------------------
print("--- 1. dict basics ---")
ages = {"alice": 30, "bob": 25}
ages["carol"] = 35            # insert / update    O(1)
print("ages:", ages)
print("ages['bob'] =", ages["bob"])          # O(1) lookup
print("'dave' in ages:", "dave" in ages)     # O(1) membership (checks KEYS)

# Missing key with [] -> KeyError. Use .get() with a default instead.
try:
    ages["dave"]
except KeyError:
    print("ages['dave'] -> KeyError")
print("ages.get('dave', 0) =", ages.get("dave", 0))

del ages["bob"]                              # delete  O(1)
print("after del:", ages)
print("pop carol ->", ages.pop("carol"), "| now:", ages)

# Looping
scores = {"x": 3, "y": 7, "z": 5}
for key in scores:                     # keys
    print("key", key, end="; ")
print()
for key, value in scores.items():      # key and value together
    print(key, "=", value, end="; ")
print()
print("keys:", list(scores.keys()), "values:", list(scores.values()))
# Dicts remember insertion order (Python 3.7+).

# Key with the largest value
print("best key:", max(scores, key=scores.get))

# Dict comprehension
sq = {x: x * x for x in range(5)}
print("squares dict:", sq)

# ---------------------------------------------------------------
# 2. DICT PATTERN: FREQUENCY COUNTING
# ---------------------------------------------------------------
print("\n--- 2. Counting ---")
text = "mississippi"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1     # the classic counting line
print("freq:", freq)

# ---------------------------------------------------------------
# 3. DICT PATTERN: "HAVE I SEEN WHAT I NEED?" (Two Sum)
# ---------------------------------------------------------------
print("\n--- 3. Two Sum ---")


def two_sum_slow(nums, target):        # O(n^2): try every pair
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


def two_sum(nums, target):             # O(n): one pass with a dict
    seen = {}                          # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:               # O(1) instead of scanning the list
            return [seen[need], i]
        seen[x] = i
    return []


print("two_sum_slow:", two_sum_slow([2, 7, 11, 15], 9))
print("two_sum     :", two_sum([2, 7, 11, 15], 9))

# Grouping: anagrams share the same sorted letters
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for w in words:
    key = "".join(sorted(w))           # "eat" -> "aet"
    groups.setdefault(key, []).append(w)
print("anagram groups:", list(groups.values()))

# ---------------------------------------------------------------
# 4. SETS - unique items, O(1) membership
# ---------------------------------------------------------------
print("\n--- 4. Sets ---")
s = {3, 1, 4, 1, 5}            # duplicates removed automatically
print("s:", s)
s.add(9)                       # O(1)
s.discard(100)                 # remove if present, no error
s.remove(3)                    # remove, KeyError if missing
print("after add/discard/remove:", s)
print("4 in s:", 4 in s)       # O(1)  (list would be O(n))
empty = set()                  # NOTE: {} is an empty DICT, not a set!
print("type({}) =", type({}).__name__, "| type(set()) =", type(empty).__name__)

a, b = {1, 2, 3, 4}, {3, 4, 5}
print("a | b (union)       :", a | b)
print("a & b (intersection):", a & b)
print("a - b (difference)  :", a - b)
print("a ^ b (symmetric)   :", a ^ b)

# Pattern: remove duplicates / detect duplicates
nums = [4, 2, 4, 1, 2]
print("unique:", set(nums), "| has duplicate:", len(set(nums)) != len(nums))

# Pattern: "visited" set (used in every graph BFS / DFS)
visited = set()
for node in ["A", "B", "A", "C", "B"]:
    if node in visited:
        print("already visited", node)
        continue
    visited.add(node)
print("visited:", sorted(visited))

# ---------------------------------------------------------------
# 5. TUPLES - immutable, ordered, hashable
# ---------------------------------------------------------------
print("\n--- 5. Tuples ---")
point = (3, 4)
x, y = point                   # unpacking
print("point:", point, "x =", x, "y =", y)
single = (5,)                  # one-element tuple NEEDS the comma
print("type((5)) =", type((5)).__name__, "| type((5,)) =", type(single).__name__)

try:
    point[0] = 10
except TypeError:
    print("point[0] = 10 -> TypeError (tuples are immutable)")

# Because tuples are immutable they are HASHABLE -> usable as dict keys / set items.
# Lists are NOT hashable.
seen_cells = {(0, 0), (1, 2)}          # grid coordinates in a set
print("(1, 2) in seen_cells:", (1, 2) in seen_cells)
dist = {("A", "B"): 5, ("B", "C"): 3}  # edge -> weight
print("dist[('A','B')] =", dist[("A", "B")])
try:
    bad = {[1, 2]: "x"}
except TypeError:
    print("list as dict key -> TypeError (unhashable)")

# Tuples compare element by element -> great for sorting by several keys
people = [("bob", 25), ("alice", 30), ("carol", 25)]
# sort by age ascending, then by name ascending
print("sorted:", sorted(people, key=lambda p: (p[1], p[0])))
# sort by age DESCENDING, name ascending (negate the number)
print("sorted:", sorted(people, key=lambda p: (-p[1], p[0])))

# ---------------------------------------------------------------
# 6. WHICH ONE DO I USE?
# ---------------------------------------------------------------
# list  : ordered items, access by position, duplicates OK
# tuple : fixed group of values (a point, a pair), dict key, return values
# set   : "have I seen this?", uniqueness, set math
# dict  : map a key to data (counts, indexes, graph adjacency lists)
print("\n--- 6. Graph as a dict of lists (adjacency list) ---")
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": [],
}
for node, nbrs in graph.items():
    print(node, "->", nbrs)

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Find the first character in "aabbcdd" that appears exactly once.
# 2. Given [1, 2, 3] and [2, 3, 4], print the common elements using sets.
# 3. Count how many times each word appears in "the cat and the hat".
# 4. Build an adjacency dict from edges [(1,2), (1,3), (2,3)] (undirected).