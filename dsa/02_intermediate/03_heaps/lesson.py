"""
DSA LEVEL 2 - TOPIC 3: HEAPS / PRIORITY QUEUES
==============================================
Run:  python lesson.py

Prerequisite: 01_arrays, 01_binary_trees.

Contents
  1. What a heap is (the heap property)
  2. Storing a complete binary tree in an array
  3. A min-heap from scratch: push (sift up), pop (sift down)
  4. heapify in O(n)
  5. Heap sort
  6. Python's heapq (and the max-heap trick)
  7. Pattern: top-k with a size-k heap
  8. Pattern: merge k sorted lists
  9. Pattern: two heaps (running median)
 10. Pattern: greedy scheduling with a heap
 11. How to recognize which pattern to use
"""
import heapq

# =================================================================
# 1. WHAT A HEAP IS
# =================================================================
# A MIN-HEAP is a binary tree where every parent is <= its children.
# So the smallest value is always at the root: peek is O(1).
#
#            1
#          /   \
#         3     2
#        / \   /
#       7   4 5
#
# It is NOT sorted: in array order it reads 1, 3, 2, 7, 4, 5 (3 comes before
# 2), and 7 sits on a higher level than 5 even though 5 < 7. Only each
# parent-child pair is ordered; siblings and cousins have no order at all.
# It only promises "the top is the smallest". That weaker promise is what
# makes push and pop cheap: O(log n), the height of the tree.
#
# A heap is also a COMPLETE tree: every level is full except maybe the last,
# which fills from left to right. Complete trees fit perfectly in an array.

# =================================================================
# 2. ARRAY LAYOUT
# =================================================================
#   index:   0  1  2  3  4  5
#   value:   1  3  2  7  4  5
#
#   parent(i) = (i - 1) // 2
#   left(i)   = 2 * i + 1
#   right(i)  = 2 * i + 2
# No pointers needed at all.
print("=== 2. Array layout ===")
arr = [1, 3, 2, 7, 4, 5]
for i in range(len(arr)):
    kids = [arr[c] for c in (2 * i + 1, 2 * i + 2) if c < len(arr)]
    print(f"  index {i} value {arr[i]} -> children {kids}")


# =================================================================
# 3. A MIN-HEAP FROM SCRATCH
# =================================================================
class MinHeap:
    def __init__(self):
        self.a = []

    def __len__(self):
        return len(self.a)

    def peek(self):                      # O(1)
        return self.a[0]

    def push(self, x):                   # O(log n)
        self.a.append(x)                 # put it at the end (keeps it complete)
        self._sift_up(len(self.a) - 1)   # then bubble it up while it is too small

    def pop(self):                       # O(log n)
        a = self.a
        top = a[0]
        last = a.pop()                   # remove the last leaf
        if a:
            a[0] = last                  # move it to the root...
            self._sift_down(0)           # ...and push it down to its place
        return top

    def _sift_up(self, i):
        a = self.a
        while i > 0:
            parent = (i - 1) // 2
            if a[i] >= a[parent]:
                break
            a[i], a[parent] = a[parent], a[i]
            i = parent

    def _sift_down(self, i):
        a, n = self.a, len(self.a)
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and a[child] < a[smallest]:
                    smallest = child
            if smallest == i:
                break
            a[i], a[smallest] = a[smallest], a[i]
            i = smallest


print("\n=== 3. MinHeap from scratch ===")
h = MinHeap()
for x in [5, 3, 8, 1, 9, 2]:
    h.push(x)
    print(f"  push {x} -> array {h.a}")
print("pops:", [h.pop() for _ in range(len(h))])


# =================================================================
# 4. HEAPIFY IN O(n)
# =================================================================
# Pushing n items one by one is O(n log n). Faster: sift DOWN every non-leaf
# node, from the last one back to the root. Most nodes are near the bottom
# and barely move, so the total work is O(n).
def heapify(a):
    h = MinHeap()
    h.a = a
    for i in range(len(a) // 2 - 1, -1, -1):
        h._sift_down(i)
    return a


print("\n=== 4. heapify ===")
print("heapify([9, 7, 5, 3, 1, 8]) ->", heapify([9, 7, 5, 3, 1, 8]))


# =================================================================
# 5. HEAP SORT - O(n log n), O(1) extra space
# =================================================================
# Build a MAX-heap, then repeatedly swap the max to the end and shrink.
def heap_sort(a):
    n = len(a)

    def sift_down(i, size):
        while True:
            big = i
            for c in (2 * i + 1, 2 * i + 2):
                if c < size and a[c] > a[big]:
                    big = c
            if big == i:
                return
            a[i], a[big] = a[big], a[i]
            i = big

    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]      # biggest goes to its final place
        sift_down(0, end)
    return a


print("\n=== 5. Heap sort ===")
print("heap_sort([4, 10, 3, 5, 1]) ->", heap_sort([4, 10, 3, 5, 1]))

# =================================================================
# 6. PYTHON'S heapq
# =================================================================
# heapq works on a plain list and is always a MIN-heap.
#   heapq.heappush(h, x)        O(log n)
#   heapq.heappop(h)            O(log n)
#   h[0]                        O(1) peek
#   heapq.heapify(list)         O(n)
#   heapq.heappushpop(h, x)     push then pop, faster than both
#   heapq.nlargest(k, it) / nsmallest(k, it)
# MAX-heap trick: push -x, and negate again when you pop.
# Tuples compare element by element: push (priority, tiebreak, item).
print("\n=== 6. heapq ===")
h = [5, 1, 8, 3]
heapq.heapify(h)
heapq.heappush(h, 0)
print("min:", h[0], "| popped:", heapq.heappop(h), heapq.heappop(h))
mx = []
for x in [5, 1, 8, 3]:
    heapq.heappush(mx, -x)
print("max-heap pops:", [-heapq.heappop(mx) for _ in range(len(mx))])
tasks = [(2, "email"), (1, "fix bug"), (3, "lunch")]
heapq.heapify(tasks)
print("by priority:", [heapq.heappop(tasks)[1] for _ in range(3)])


# =================================================================
# 7. TOP-K WITH A SIZE-k HEAP
# =================================================================
# k largest: keep a MIN-heap of size k. Its top is the smallest of the k
# largest so far; anything smaller than it can't be in the answer.
# O(n log k) time, O(k) space - better than sorting when k << n.
def k_largest(nums, k):
    h = []
    for x in nums:
        if len(h) < k:
            heapq.heappush(h, x)
        elif x > h[0]:
            heapq.heapreplace(h, x)      # pop the smallest, push x
    return sorted(h, reverse=True)


print("\n=== 7. Top-k ===")
print("3 largest of [3,2,1,5,6,4]:", k_largest([3, 2, 1, 5, 6, 4], 3))


# =================================================================
# 8. MERGE K SORTED LISTS
# =================================================================
# The heap holds ONE candidate per list: the smallest unused element.
# Pop the smallest, then push the next element from the SAME list.
# O(N log k) for N total elements.
def merge_k(lists):
    h = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(h)
    out = []
    while h:
        val, i, j = heapq.heappop(h)     # i = which list, j = position in it
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(h, (lists[i][j + 1], i, j + 1))
    return out


print("\n=== 8. Merge k sorted ===")
print("merge_k:", merge_k([[1, 4, 7], [2, 5, 8], [0, 3, 6, 9]]))


# =================================================================
# 9. TWO HEAPS: RUNNING MEDIAN
# =================================================================
# low  = max-heap with the smaller half (stored negated)
# high = min-heap with the larger half
# Keep len(low) == len(high) or len(low) == len(high) + 1.
# The median is then low's top, or the average of both tops.
class RunningMedian:
    def __init__(self):
        self.low, self.high = [], []

    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))  # move low's max up
        if len(self.high) > len(self.low):                   # rebalance
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


print("\n=== 9. Running median ===")
rm = RunningMedian()
for x in [5, 15, 1, 3, 8]:
    rm.add(x)
    print(f"  add {x:>2} -> median {rm.median()}")


# =================================================================
# 10. GREEDY WITH A HEAP: MEETING ROOMS
# =================================================================
# Minimum rooms for meetings [start, end): sort by start; a min-heap holds
# the END times of rooms in use. If the earliest-ending room is free by the
# time the next meeting starts, reuse it.
def min_rooms(meetings):
    ends = []
    for start, end in sorted(meetings):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)   # reuse the room that frees first
        else:
            heapq.heappush(ends, end)      # open a new room
    return len(ends)


print("\n=== 10. Meeting rooms ===")
print("min_rooms([[0,30],[5,10],[15,20]]) =", min_rooms([[0, 30], [5, 10], [15, 20]]))

# =================================================================
# 11. WHICH PATTERN?
# =================================================================
#   "k largest / smallest / most frequent / closest" -> size-k heap
#   "k sorted lists / streams", "smallest range"     -> heap of one item per list
#   "median of a stream"                             -> two heaps
#   "always process the cheapest / earliest next"    -> heap (Dijkstra, scheduling)
#   "rooms / machines needed"                        -> heap of end times
#   need ONLY min (or max) + insert, not full order  -> heap beats sorting
print("\nDone. Now open exercises.py!")