"""
LESSON 06 - Built-in DSA Toolkit
================================
Run:  python 06_builtin_tools.py

Python ships ready-made data structures. Knowing them saves you from
writing (and debugging) your own in interviews and contests.

    Stack          -> list (append / pop)
    Queue / Deque  -> collections.deque
    Counting       -> collections.Counter
    Grouping       -> collections.defaultdict
    Priority queue -> heapq
    Binary search  -> bisect
"""
from collections import deque, Counter, defaultdict
import heapq
import bisect

# ---------------------------------------------------------------
# 1. STACK (Last In, First Out) - just use a list
# ---------------------------------------------------------------
print("--- 1. Stack ---")
stack = []
stack.append(1)        # push   O(1)
stack.append(2)
stack.append(3)
print("stack:", stack, "| top:", stack[-1])   # peek
print("pop ->", stack.pop(), "| stack:", stack)
print("is empty?", not stack)


# Classic stack problem: balanced brackets
def is_balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    st = []
    for ch in s:
        if ch in "([{":
            st.append(ch)
        elif ch in pairs:
            if not st or st.pop() != pairs[ch]:
                return False
    return not st      # balanced only if nothing is left open


for test in ["([]{})", "([)]", "((", ""]:
    print(f"is_balanced({test!r}) = {is_balanced(test)}")

# Iterative DFS with an explicit stack (no recursion limit!)
graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
visited, order = set(), []
st = ["A"]
while st:
    node = st.pop()
    if node in visited:
        continue
    visited.add(node)
    order.append(node)
    for nbr in reversed(graph[node]):   # reversed -> visit in listed order
        st.append(nbr)
print("DFS order:", order)

# ---------------------------------------------------------------
# 2. QUEUE (First In, First Out) - use deque, NOT list.pop(0)
# ---------------------------------------------------------------
print("\n--- 2. Queue / deque ---")
q = deque()
q.append(1)            # enqueue at the right    O(1)
q.append(2)
q.append(3)
print("popleft ->", q.popleft(), "| q:", list(q))   # dequeue  O(1)
q.appendleft(0)        # add at the left         O(1)
print("after appendleft(0):", list(q))
print("pop right ->", q.pop(), "| q[0] =", q[0])

# Sliding window of the last 3 items
window = deque(maxlen=3)
for x in [1, 2, 3, 4, 5]:
    window.append(x)   # oldest item drops out automatically
print("last 3:", list(window))

# BFS = queue. Gives shortest path (fewest edges) in an unweighted graph.
def bfs_distances(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nbr in graph[node]:
            if nbr not in dist:        # dist doubles as the visited set
                dist[nbr] = dist[node] + 1
                q.append(nbr)
    return dist


print("BFS distances from A:", bfs_distances(graph, "A"))

# ---------------------------------------------------------------
# 3. COUNTER - frequency counting in one line
# ---------------------------------------------------------------
print("\n--- 3. Counter ---")
c = Counter("mississippi")
print("Counter:", dict(c))
print("c['s'] =", c["s"], "| c['z'] =", c["z"], "(missing -> 0, no KeyError)")
print("most_common(2):", c.most_common(2))
print("anagram check:", Counter("listen") == Counter("silent"))
words = "the cat and the hat and the bat".split()
print("word counts:", Counter(words).most_common(3))

# ---------------------------------------------------------------
# 4. DEFAULTDICT - dict that creates missing values for you
# ---------------------------------------------------------------
print("\n--- 4. defaultdict ---")
adj = defaultdict(list)            # missing key -> new empty list
edges = [(1, 2), (1, 3), (2, 3), (3, 4)]
for u, v in edges:
    adj[u].append(v)               # no "if u not in adj" needed
    adj[v].append(u)               # undirected: add both directions
print("adjacency:", dict(adj))

counts = defaultdict(int)          # missing key -> 0
for ch in "banana":
    counts[ch] += 1
print("counts:", dict(counts))

# ---------------------------------------------------------------
# 5. HEAPQ - priority queue (min-heap)
# ---------------------------------------------------------------
# A heap always gives you the SMALLEST item in O(1), and
# push/pop cost O(log n). Used for: top-k, Dijkstra, merging sorted lists.
print("\n--- 5. heapq ---")
h = []
for x in [5, 1, 8, 3, 2]:
    heapq.heappush(h, x)           # O(log n)
print("heap list (not fully sorted!):", h)
print("smallest h[0] =", h[0])
print("pop in order:", [heapq.heappop(h) for _ in range(len(h))])

nums = [7, 2, 9, 4, 1]
heapq.heapify(nums)                # turn a list into a heap in O(n)
print("heapify:", nums)

# MAX-heap trick: Python only has a min-heap, so push NEGATIVE values
mx = []
for x in [5, 1, 8, 3]:
    heapq.heappush(mx, -x)
print("largest =", -heapq.heappop(mx))

# Heap of tuples: ordered by the first element (priority), then the next
tasks = []
heapq.heappush(tasks, (2, "write code"))
heapq.heappush(tasks, (1, "read problem"))
heapq.heappush(tasks, (3, "test"))
while tasks:
    priority, name = heapq.heappop(tasks)
    print("  priority", priority, "->", name)

data = [10, 4, 7, 1, 15, 3]
print("3 largest :", heapq.nlargest(3, data))
print("3 smallest:", heapq.nsmallest(3, data))


# Top-k with a heap of size k -> O(n log k)
def kth_largest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)    # throw away the smallest
    return heap[0]                 # smallest of the k largest


print("2nd largest of", data, "=", kth_largest(data, 2))

# ---------------------------------------------------------------
# 6. BISECT - binary search on a SORTED list, O(log n)
# ---------------------------------------------------------------
print("\n--- 6. bisect ---")
arr = [1, 3, 3, 3, 5, 8]
#      0  1  2  3  4  5
print("bisect_left(arr, 3)  =", bisect.bisect_left(arr, 3))    # first index >= 3 -> 1
print("bisect_right(arr, 3) =", bisect.bisect_right(arr, 3))   # first index >  3 -> 4
print("count of 3s =", bisect.bisect_right(arr, 3) - bisect.bisect_left(arr, 3))
print("bisect_left(arr, 4)  =", bisect.bisect_left(arr, 4))    # where 4 would go -> 4


def contains(sorted_arr, x):
    i = bisect.bisect_left(sorted_arr, x)
    return i < len(sorted_arr) and sorted_arr[i] == x


print("contains 5:", contains(arr, 5), "| contains 4:", contains(arr, 4))
bisect.insort(arr, 4)          # insert keeping the list sorted (O(n) shift)
print("after insort(4):", arr)


# Writing binary search yourself (you MUST know this by heart)
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


print("binary_search(arr, 8) =", binary_search(arr, 8))

# ---------------------------------------------------------------
# 7. SORTING POWER TOOLS
# ---------------------------------------------------------------
print("\n--- 7. Sorting ---")
words = ["banana", "Apple", "cherry", "fig"]
print("default     :", sorted(words))                  # uppercase first
print("ignore case :", sorted(words, key=str.lower))
print("by length   :", sorted(words, key=len))
print("len desc    :", sorted(words, key=len, reverse=True))

intervals = [[5, 7], [1, 3], [2, 4], [1, 2]]
intervals.sort(key=lambda iv: iv[0])     # sort by start (interval problems)
print("by start    :", intervals)
# Python's sort is STABLE: equal keys keep their original order.
# [1,3] stays before [1,2] because it came first.

# Sort indexes by value (e.g. to remember original positions)
vals = [30, 10, 20]
idx = sorted(range(len(vals)), key=lambda i: vals[i])
print("indexes sorted by value:", idx)

# ---------------------------------------------------------------
# 8. CHEAT SHEET
# ---------------------------------------------------------------
# Need...                         Use...
# push/pop at one end             list  (append, pop)
# push/pop at both ends           deque (append, appendleft, pop, popleft)
# count things                    Counter
# dict of lists / sets / ints     defaultdict(list / set / int)
# always get the min (or max)     heapq (negate for max)
# search in a sorted list         bisect / your own binary search
# fast "seen before?"             set

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Use a stack to reverse the string "stack".
# 2. Use deque to simulate a ticket line: 5 people join, 2 get served.
# 3. Use Counter to find the most common letter in "abracadabra".
# 4. Use heapq to merge [1,4,7], [2,5,8], [3,6,9] into one sorted list
#    (hint: push (value, list_index, element_index) tuples).