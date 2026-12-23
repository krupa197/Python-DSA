"""
DSA LEVEL 1 - TOPIC 6: QUEUES
=============================
Run:  python lesson.py

Prerequisite: 04_linked_lists, 05_stacks.

Contents
  1. What a queue is (FIFO)
  2. Why list.pop(0) is the wrong queue
  3. A queue from scratch: linked list, and circular array
  4. collections.deque (double-ended queue)
  5. Queue from two stacks (amortized O(1))
  6. Pattern: BFS on a grid (shortest path in steps)
  7. Pattern: level-by-level processing
  8. Pattern: monotonic deque (sliding window maximum)
  9. Pattern: simulation (rounds / time steps)
 10. How to recognize which pattern to use
"""
from collections import deque

# =================================================================
# 1. WHAT A QUEUE IS
# =================================================================
# FIFO = First In, First Out. Like a line at a ticket counter:
# join at the BACK (enqueue), leave from the FRONT (dequeue).
#
#   front -> [1] [2] [3] <- back        dequeue -> 1
#
# Uses: task scheduling, printers, message queues, and BFS (the most
# important one for DSA): process things in the order they were found.

# =================================================================
# 2. WHY NOT list.pop(0)?
# =================================================================
# list.pop(0) shifts every remaining element left: O(n) per dequeue.
# n dequeues -> O(n^2). Use deque.popleft() (O(1)) instead.
# (08_big_o_complexity.py in python_dsa_basics times the difference.)


# =================================================================
# 3. QUEUES FROM SCRATCH
# =================================================================
class _Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedQueue:
    """Keep pointers to BOTH ends: dequeue at head, enqueue at tail."""

    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def enqueue(self, x):               # O(1)
        node = _Node(x)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node            # queue was empty
        self.tail = node
        self.size += 1

    def dequeue(self):                  # O(1)
        if self.head is None:
            raise IndexError("dequeue from empty queue")
        val = self.head.val
        self.head = self.head.next
        if self.head is None:
            self.tail = None            # queue became empty
        self.size -= 1
        return val


class CircularQueue:
    """Fixed-capacity array. 'front' index + size; positions wrap with %.

       capacity 5, after enqueue 1..4 and two dequeues, then enqueue 5, 6:
         index:  0  1  2  3  4
         data :  6  .  3  4  5      front = 2, size = 4
         (6 wrapped around to index 0)
    """

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.front = 0
        self.size = 0

    def enqueue(self, x):               # O(1)
        if self.size == len(self.data):
            return False                # full
        back = (self.front + self.size) % len(self.data)
        self.data[back] = x
        self.size += 1
        return True

    def dequeue(self):                  # O(1)
        if self.size == 0:
            raise IndexError("dequeue from empty queue")
        val = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % len(self.data)
        self.size -= 1
        return val


print("=== 3. Queues from scratch ===")
lq = LinkedQueue()
for x in [1, 2, 3]:
    lq.enqueue(x)
print("LinkedQueue:", lq.dequeue(), lq.dequeue(), "| size:", lq.size)

cq = CircularQueue(5)
for x in [1, 2, 3, 4]:
    cq.enqueue(x)
cq.dequeue()
cq.dequeue()
cq.enqueue(5)
cq.enqueue(6)
print("CircularQueue data:", cq.data, "| front:", cq.front, "| size:", cq.size)
print("enqueue(7) ->", cq.enqueue(7), "(fills the last slot) | enqueue(8) ->",
      cq.enqueue(8), "(full)")

# =================================================================
# 4. collections.deque
# =================================================================
# Double-ended queue: O(1) append / pop at BOTH ends.
#   q.append(x)      add to back        q.popleft()   remove from front
#   q.appendleft(x)  add to front       q.pop()       remove from back
#   q[0], q[-1]      peek front / back  (indexing the middle is O(n))
print("\n=== 4. deque ===")
q = deque([1, 2, 3])
q.append(4)
q.appendleft(0)
print("deque:", list(q), "| popleft:", q.popleft(), "| pop:", q.pop(), "| now:", list(q))
q.rotate(1)                             # move the last element to the front
print("after rotate(1):", list(q))


# =================================================================
# 5. QUEUE FROM TWO STACKS
# =================================================================
# Push into 'inbox'. To dequeue, if 'outbox' is empty, pour the whole inbox
# into it (this reverses the order, so the oldest is on top).
# Every element moves at most twice -> amortized O(1) per operation.
class TwoStackQueue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def enqueue(self, x):
        self.inbox.append(x)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()


print("\n=== 5. Queue from two stacks ===")
tq = TwoStackQueue()
tq.enqueue(1)
tq.enqueue(2)
first = tq.dequeue()
tq.enqueue(3)
print("dequeues:", first, tq.dequeue(), tq.dequeue())

# =================================================================
# 6. BFS ON A GRID
# =================================================================
# BFS explores in "rings": everything 1 step away, then 2 steps, ...
# So the FIRST time BFS reaches a cell, it used the fewest steps.
# Rule: mark a cell visited when you PUSH it (not when you pop it),
# otherwise the same cell can be pushed many times.
print("\n=== 6. BFS shortest path in a grid ===")
maze = [
    "S.#.",
    ".##.",
    "...E",
]


def shortest_steps(grid):
    rows, cols = len(grid), len(grid[0])
    start = next((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "S")
    q = deque([(start[0], start[1], 0)])     # (row, col, distance)
    seen = {start}
    while q:
        r, c, d = q.popleft()
        if grid[r][c] == "E":
            return d
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#"
                    and (nr, nc) not in seen):
                seen.add((nr, nc))
                q.append((nr, nc, d + 1))
    return -1


print("maze:", *maze, sep="\n  ")
print("shortest_steps =", shortest_steps(maze))

# =================================================================
# 7. LEVEL-BY-LEVEL PROCESSING
# =================================================================
# Freeze the queue length at the start of a round: exactly those items are
# "this level". Everything they add belongs to the next level.
print("\n=== 7. Levels ===")
graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": ["F"], "F": []}


def levels(start):
    out, q, seen = [], deque([start]), {start}
    while q:
        level = []
        for _ in range(len(q)):              # only the current level
            node = q.popleft()
            level.append(node)
            for nbr in graph[node]:
                if nbr not in seen:
                    seen.add(nbr)
                    q.append(nbr)
        out.append(level)
    return out


print("levels from A:", levels("A"))

# =================================================================
# 8. MONOTONIC DEQUE - SLIDING WINDOW MAXIMUM
# =================================================================
# Maximum of every window of size k. Brute force: O(n * k).
# Keep a deque of INDEXES whose values are decreasing:
#  - the front is always the maximum of the window
#  - before adding x, pop smaller values from the back (they can never be
#    a maximum again: x is bigger AND stays in the window longer)
#  - pop the front when it slides out of the window
# Each index enters and leaves once -> O(n).
print("\n=== 8. Sliding window maximum ===")


def window_max(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:                   # front index left the window
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


print("window_max([1,3,-1,-3,5,3,6,7], 3) =", window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))

# =================================================================
# 9. SIMULATION
# =================================================================
# Round-robin: each person gets one turn, then goes to the back of the line.
# Josephus problem: every k-th person leaves the circle. Who is last?
print("\n=== 9. Simulation ===")


def josephus(n, k):
    circle = deque(range(1, n + 1))
    while len(circle) > 1:
        circle.rotate(-(k - 1))              # skip k-1 people to the back
        circle.popleft()                     # the k-th leaves
    return circle[0]


print("josephus(7, 3) =", josephus(7, 3))

# =================================================================
# 10. WHICH PATTERN?
# =================================================================
#   "process in arrival order", scheduling        -> queue (deque)
#   "shortest path", "minimum steps" (unweighted) -> BFS with a queue
#   "level by level", "spreads every minute"      -> BFS with level loop
#   "max / min of every window"                   -> monotonic deque
#   "take turns", "rounds", "circle"              -> deque simulation (rotate)
#   need both ends                                -> deque
print("\nDone. Now open exercises.py!")