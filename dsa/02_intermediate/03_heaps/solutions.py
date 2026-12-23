"""
HEAPS - SOLUTIONS (look only after trying exercises.py!)
========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
import heapq
from collections import Counter, deque

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. k-th largest - O(n log k). A min-heap of size k holds the k largest
#    seen so far; its top (the smallest of them) is the k-th largest.
def kth_largest(nums, k):
    h = []
    for x in nums:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)
    return h[0]


# 2. Last stone weight - O(n log n). Max-heap via negated values.
def last_stone_weight(stones):
    h = [-s for s in stones]
    heapq.heapify(h)
    while len(h) > 1:
        y = -heapq.heappop(h)          # heaviest
        x = -heapq.heappop(h)          # second heaviest
        if y != x:
            heapq.heappush(h, -(y - x))
    return -h[0] if h else 0


# 3. k-th largest in a stream - O(log k) per add. Problem 1, kept alive.
class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.h = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.h, val)
        if len(self.h) > self.k:
            heapq.heappop(self.h)
        return self.h[0]


# ---------------- CORE ----------------

# 4. Min-heap from scratch - push / pop O(log n), peek O(1).
class MinHeap:
    def __init__(self):
        self.a = []

    def push(self, x):
        a = self.a
        a.append(x)
        i = len(a) - 1
        while i > 0:                                   # sift up
            parent = (i - 1) // 2
            if a[parent] <= a[i]:
                break
            a[parent], a[i] = a[i], a[parent]
            i = parent

    def pop(self):
        a = self.a
        top = a[0]
        last = a.pop()
        if a:
            a[0] = last
            i, n = 0, len(a)
            while True:                                # sift down
                smallest = i
                for c in (2 * i + 1, 2 * i + 2):
                    if c < n and a[c] < a[smallest]:
                        smallest = c
                if smallest == i:
                    break
                a[i], a[smallest] = a[smallest], a[i]
                i = smallest
        return top

    def peek(self):
        return self.a[0]

    def size(self):
        return len(self.a)


# 5. k closest points - O(n log k). Max-heap (negated distance) of size k:
#    the farthest of the current k sits on top and is evicted first.
def k_closest(points, k):
    h = []
    for x, y in points:
        heapq.heappush(h, (-(x * x + y * y), x, y))
        if len(h) > k:
            heapq.heappop(h)
    return [[x, y] for _, x, y in h]


# 6. Top k words - O(n log k). The key (-count, word) puts the most frequent
#    first and breaks ties alphabetically.
def top_k_words(words, k):
    counts = Counter(words)
    return heapq.nsmallest(k, counts, key=lambda w: (-counts[w], w))


# 7. Merge k sorted lists - O(N log k). One "front" element per list in the heap.
#    The list index in the tuple also breaks ties between equal values.
def merge_k_sorted(lists):
    h = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(h)
    out = []
    while h:
        val, i, j = heapq.heappop(h)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(h, (lists[i][j + 1], i, j + 1))
    return out


# 8. Meeting rooms - O(n log n). Sort by start; the heap holds end times.
#    If the room that frees first is free (end <= start), reuse it.
def min_meeting_rooms(intervals):
    ends = []
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)


# ---------------- CHALLENGE ----------------

# 9. Median finder - add O(log n), median O(1).
#    low = max-heap (negated) of the smaller half, high = min-heap of the rest.
#    Every new number passes through low into high, which keeps the halves
#    ordered; then rebalance so low has the extra element if any.
class MedianFinder:
    def __init__(self):
        self.low, self.high = [], []

    def add_num(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def find_median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


# 10. Task scheduler - O(T log 26). Simulate time:
#     run the task with the most copies left; a task that ran waits in a
#     queue until time + n, then returns to the heap.
#     (Counting formula: max(len(tasks), (max_count - 1) * (n + 1) + ties).)
def least_interval(tasks, n):
    heap = [-c for c in Counter(tasks).values()]
    heapq.heapify(heap)
    cooling = deque()                      # (negated count left, time it is ready)
    time = 0
    while heap or cooling:
        time += 1
        if heap:
            left = heapq.heappop(heap) + 1     # one copy done (counts are negative)
            if left:
                cooling.append((left, time + n))
        if cooling and cooling[0][1] == time:
            heapq.heappush(heap, cooling.popleft()[0])
    return time


# 11. Reorganize string - O(n log 26). Greedy: always place the most frequent
#     character, but keep the one just used OUT of the heap for one step so it
#     can't be placed twice in a row. If we get stuck, it was impossible.
def reorganize_string(s):
    heap = [(-c, ch) for ch, c in Counter(s).items()]
    heapq.heapify(heap)
    out = []
    prev = None                            # (negated count, char) waiting one step
    while heap:
        c, ch = heapq.heappop(heap)
        out.append(ch)
        if prev and prev[0] < 0:
            heapq.heappush(heap, prev)
        prev = (c + 1, ch)
    return "".join(out) if len(out) == len(s) else ""


# 12. Smallest range covering k lists - O(N log k).
#     Keep one pointer per list. The range is [heap min, current max].
#     Only advancing the list with the MINIMUM can shrink the range.
#     Minimums only grow, so the first range of a given width has the
#     smallest start (strict '<' keeps it).
def smallest_range(lists):
    h = [(lst[0], i, 0) for i, lst in enumerate(lists)]
    heapq.heapify(h)
    cur_max = max(lst[0] for lst in lists)
    best = None
    while True:
        val, i, j = h[0]
        if best is None or cur_max - val < best[1] - best[0]:
            best = [val, cur_max]
        if j + 1 == len(lists[i]):         # this list is used up: can't continue
            return best
        nxt = lists[i][j + 1]
        heapq.heapreplace(h, (nxt, i, j + 1))
        cur_max = max(cur_max, nxt)


if __name__ == "__main__":
    run_tests(TESTS, globals())