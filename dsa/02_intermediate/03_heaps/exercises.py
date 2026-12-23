"""
HEAPS - EXERCISES
=================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
On every problem ask: "do I need the FULL sorted order, or only the current
smallest / largest?" If only the top matters, a heap is usually the answer.

heapq reminders:  heappush(h, x)  heappop(h)  h[0]  heapify(list)
                  max-heap: push -x      priorities: push (priority, item)

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import heapq  # noqa: F401  (you will want this)
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. The k-th largest element (k-th in sorted order, duplicates count).
#    kth_largest([3, 2, 1, 5, 6, 4], 2) -> 5
#    Target: O(n log k).
#    Hint 1: sorting works (O(n log n)); try to do better.
#    Hint 2: keep a MIN-heap of the k largest seen so far; its top is the answer.
def kth_largest(nums, k):
    raise NotImplementedError


# 2. Last stone weight. Each turn, smash the two heaviest stones x <= y:
#    if x == y both vanish, else a stone of weight y - x remains.
#    Return the weight of the last stone, or 0 if none is left.
#    last_stone_weight([2, 7, 4, 1, 8, 1]) -> 1
#    Hint 1: you repeatedly need the two LARGEST: a max-heap (push negatives).
def last_stone_weight(stones):
    raise NotImplementedError


# 3. A class that keeps reporting the k-th largest of a growing stream.
#    KthLargest(3, [4, 5, 8, 2]); add(3) -> 4, add(5) -> 5, add(10) -> 5, ...
#    Hint 1: it is problem 1, kept alive between calls.
#    Hint 2: keep only k elements in a min-heap; pop when it grows past k.
class KthLargest:
    def __init__(self, k, nums):
        pass

    def add(self, val):
        raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Build a min-heap from scratch (no heapq!) on top of a Python list.
#    push(x), pop() -> smallest, peek() -> smallest, size() -> int
#    Target: push / pop O(log n), peek O(1).
#    Hint 1: parent(i) = (i - 1) // 2, children 2i + 1 and 2i + 2.
#    Hint 2: push = append + sift UP. pop = move the last item to the root
#            + sift DOWN (swap with the SMALLER child).
class MinHeap:
    def __init__(self):
        pass

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def size(self):
        raise NotImplementedError


# 5. The k points closest to the origin (0, 0). Return them as [x, y] lists,
#    in any order.
#    k_closest([[3, 3], [5, -1], [-2, 4]], 2) -> [[3, 3], [-2, 4]]
#    Target: O(n log k).
#    Hint 1: compare x*x + y*y (no square root needed).
#    Hint 2: a MAX-heap of size k: if a closer point arrives, drop the farthest.
def k_closest(points, k):
    raise NotImplementedError


# 6. The k most frequent words, most frequent first; ties in alphabetical order.
#    top_k_words(["i","love","leetcode","i","love","coding"], 2) -> ["i", "love"]
#    Hint 1: count first (Counter).
#    Hint 2: the ordering key is (-count, word); heapq.nsmallest takes a key.
def top_k_words(words, k):
    raise NotImplementedError


# 7. Merge k sorted lists into one sorted list.
#    merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]) -> [1, 1, 2, 3, 4, 4, 5, 6]
#    Target: O(N log k), N = total number of elements.
#    Hint 1: the next output is always the smallest of the k "front" elements.
#    Hint 2: heap entries (value, list_index, element_index). After popping,
#            push the next element of THAT list.
def merge_k_sorted(lists):
    raise NotImplementedError


# 8. Minimum number of rooms for meetings [start, end). A meeting ending at
#    time 5 frees its room for one starting at 5.
#    min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) -> 2
#    Hint 1: process meetings in order of START time.
#    Hint 2: a min-heap of END times of rooms in use; reuse the room that frees first.
def min_meeting_rooms(intervals):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Median of a stream. add_num(x), find_median() -> float (or int).
#    add 1, add 2 -> 1.5;  add 3 -> 2
#    Target: add O(log n), find_median O(1).
#    Hint 1: split the numbers into a smaller half and a larger half.
#    Hint 2: max-heap for the smaller half, min-heap for the larger half;
#            keep their sizes equal or the smaller half one bigger.
class MedianFinder:
    def __init__(self):
        pass

    def add_num(self, x):
        raise NotImplementedError

    def find_median(self):
        raise NotImplementedError


# 10. Task scheduler. Each task takes 1 unit; the SAME task needs at least n
#     units between two runs (the CPU may idle). Minimum total time?
#     least_interval(["A","A","A","B","B","B"], 2) -> 8   (A B idle A B idle A B)
#     Hint 1: always run the task with the MOST copies left (max-heap).
#     Hint 2: a task that just ran waits in a queue with the time it becomes
#             available again; move it back to the heap at that time.
#             (There is also a neat counting formula - find it afterwards!)
def least_interval(tasks, n):
    raise NotImplementedError


# 11. Rearrange the characters so that no two neighbours are equal.
#     Return ANY valid answer, or "" if it is impossible.
#     reorganize_string("aab") -> "aba"        reorganize_string("aaab") -> ""
#     Hint 1: greedily place the most frequent remaining character.
#     Hint 2: after using a character, hold it OUT of the heap for one step,
#             then push it back (if it still has copies).
def reorganize_string(s):
    raise NotImplementedError


# 12. Smallest range [a, b] that contains at least one number from EACH of the
#     k sorted lists. Smaller b - a wins; on a tie, the smaller a wins.
#     smallest_range([[4,10,15,24,26], [0,9,12,20], [5,18,22,30]]) -> [20, 24]
#     Target: O(N log k).
#     Hint 1: pick one element per list: the range is [min, max] of the picks.
#     Hint 2: to shrink it, advance the list holding the MINIMUM (min-heap),
#             tracking the current maximum. Stop when a list runs out.
def smallest_range(lists):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _kth_stream(cls):
    a = cls(3, [4, 5, 8, 2])
    out = [a.add(x) for x in (3, 5, 10, 9, 4)]
    b = cls(1, [])
    out += [b.add(-3), b.add(-2)]
    return out


def _min_heap(cls):
    h = cls()
    for x in (5, 3, 8, 1):
        h.push(x)
    out = [h.peek(), h.pop(), h.pop()]
    h.push(0)
    out += [h.pop(), h.pop(), h.size()]
    return out


def _min_heap_sorts(cls):
    values = [(i * 37) % 101 for i in range(200)]
    h = cls()
    for v in values:
        h.push(v)
    return [h.pop() for _ in range(len(values))] == sorted(values)


def _median(cls):
    m = cls()
    m.add_num(1)
    m.add_num(2)
    out = [m.find_median()]
    m.add_num(3)
    out.append(m.find_median())
    m.add_num(-1)
    out.append(m.find_median())
    return out


def _reorg(f, s, possible):
    r = f(s)
    if not possible:
        return r == ""
    return sorted(r) == sorted(s) and all(a != b for a, b in zip(r, r[1:]))


TESTS = {
    "kth_largest": [
        ("[3,2,1,5,6,4], 2", lambda f: f([3, 2, 1, 5, 6, 4], 2), 5),
        ("[3,2,3,1,2,4,5,5,6], 4", lambda f: f([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
        ("[1], 1", lambda f: f([1], 1), 1),
    ],
    "last_stone_weight": [
        ("[2,7,4,1,8,1]", lambda f: f([2, 7, 4, 1, 8, 1]), 1),
        ("[1]", lambda f: f([1]), 1),
        ("[2,2]", lambda f: f([2, 2]), 0),
    ],
    "KthLargest": [
        ("stream", _kth_stream, [4, 5, 5, 8, 8, -3, -2]),
    ],
    "MinHeap": [
        ("push/pop/peek/size", _min_heap, [1, 1, 3, 0, 5, 1]),
        ("200 values come out sorted", _min_heap_sorts, True),
    ],
    "k_closest": [
        ("[[1,3],[-2,2]], 1", lambda f: sorted(map(list, f([[1, 3], [-2, 2]], 1))), [[-2, 2]]),
        ("[[3,3],[5,-1],[-2,4]], 2", lambda f: sorted(map(list, f([[3, 3], [5, -1], [-2, 4]], 2))),
         [[-2, 4], [3, 3]]),
        ("k = all", lambda f: sorted(map(list, f([[0, 1], [1, 0]], 2))), [[0, 1], [1, 0]]),
    ],
    "top_k_words": [
        ("i love ...", lambda f: f(["i", "love", "leetcode", "i", "love", "coding"], 2), ["i", "love"]),
        ("the day is sunny ...",
         lambda f: f(["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4),
         ["the", "is", "sunny", "day"]),
    ],
    "merge_k_sorted": [
        ("three lists", lambda f: f([[1, 4, 5], [1, 3, 4], [2, 6]]), [1, 1, 2, 3, 4, 4, 5, 6]),
        ("no lists", lambda f: f([]), []),
        ("with an empty list", lambda f: f([[], [1]]), [1]),
    ],
    "min_meeting_rooms": [
        ("[[0,30],[5,10],[15,20]]", lambda f: f([[0, 30], [5, 10], [15, 20]]), 2),
        ("[[7,10],[2,4]]", lambda f: f([[7, 10], [2, 4]]), 1),
        ("[[1,5],[5,10]] (touching)", lambda f: f([[1, 5], [5, 10]]), 1),
        ("[[1,10],[2,7],[3,19],[8,12],[10,20],[11,30]]",
         lambda f: f([[1, 10], [2, 7], [3, 19], [8, 12], [10, 20], [11, 30]]), 4),
        ("[]", lambda f: f([]), 0),
    ],
    "MedianFinder": [
        ("add 1, 2, 3, -1", _median, [1.5, 2, 1.5]),
    ],
    "least_interval": [
        ("AAABBB, n=2", lambda f: f(list("AAABBB"), 2), 8),
        ("AAABBB, n=0", lambda f: f(list("AAABBB"), 0), 6),
        ("AAAAAABCDEFG, n=2", lambda f: f(list("AAAAAABCDEFG"), 2), 16),
    ],
    "reorganize_string": [
        ("'aab'", lambda f: _reorg(f, "aab", True), True),
        ("'aaab'", lambda f: _reorg(f, "aaab", False), True),
        ("'vvvlo'", lambda f: _reorg(f, "vvvlo", True), True),
        ("'a'", lambda f: _reorg(f, "a", True), True),
    ],
    "smallest_range": [
        ("example", lambda f: f([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]), [20, 24]),
        ("identical lists", lambda f: f([[1, 2, 3], [1, 2, 3], [1, 2, 3]]), [1, 1]),
        ("single list", lambda f: f([[5, 9]]), [5, 5]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())