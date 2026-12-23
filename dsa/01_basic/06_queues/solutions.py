"""
QUEUES - SOLUTIONS (look only after trying exercises.py!)
=========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import deque

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path

DIRS4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


# ---------------- WARM-UP ----------------

# 1. Recent counter - amortized O(1) per ping.
#    Times only increase, so old times are always at the FRONT of the queue.
class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t):
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)


# 2. Queue from two stacks - amortized O(1).
#    Each element moves inbox -> outbox at most once.
class MyQueue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def _shift(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def push(self, x):
        self.inbox.append(x)

    def pop(self):
        self._shift()
        return self.outbox.pop()

    def peek(self):
        self._shift()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox


# 3. Time to buy tickets - O(n) by counting instead of simulating.
#    While person k still needs tickets, everyone AHEAD of k buys up to t_k
#    tickets; everyone BEHIND buys up to t_k - 1 (k finishes before their
#    last round).
def time_to_buy(tickets, k):
    t_k = tickets[k]
    total = 0
    for i, t in enumerate(tickets):
        total += min(t, t_k) if i <= k else min(t, t_k - 1)
    return total


# ---------------- CORE ----------------

# 4. Circular queue - O(1) per operation. 'front' + 'size' avoid the classic
#    "is it full or empty?" confusion of front == back.
class MyCircularQueue:
    def __init__(self, k):
        self.data = [0] * k
        self.k = k
        self.head = 0
        self.size = 0

    def enqueue(self, x):
        if self.size == self.k:
            return False
        self.data[(self.head + self.size) % self.k] = x
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True

    def front(self):
        return -1 if self.size == 0 else self.data[self.head]

    def rear(self):
        return -1 if self.size == 0 else self.data[(self.head + self.size - 1) % self.k]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.k


# 5. Number of islands - O(rows * cols). Each new unvisited land cell starts
#    a BFS that marks its whole island.
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                islands += 1
                seen.add((r, c))
                q = deque([(r, c)])
                while q:
                    cr, cc = q.popleft()
                    for dr, dc in DIRS4:
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == "1" and (nr, nc) not in seen):
                            seen.add((nr, nc))
                            q.append((nr, nc))
    return islands


# 6. Rotting oranges - O(rows * cols). Multi-source BFS: all rotten oranges
#    start in the queue together; each BFS level is one minute.
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    grid = [row[:] for row in grid]          # don't modify the caller's grid
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while q and fresh:
        for _ in range(len(q)):              # one minute = one level
            r, c = q.popleft()
            for dr, dc in DIRS4:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1


# 7. Shortest path in a binary grid - O(n^2). BFS with 8 directions;
#    the first time we reach the corner is the shortest path.
def shortest_path_binary(grid):
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]:
        return -1
    q = deque([(0, 0, 1)])
    seen = {(0, 0)}
    while q:
        r, c, d = q.popleft()
        if (r, c) == (n - 1, n - 1):
            return d
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0
                        and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
    return -1


# 8. Sliding window maximum - O(n). Deque of indexes, values decreasing:
#    the front is the window max. Smaller values behind a new big value can
#    never be the max again, so they are dropped.
def window_max(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


# ---------------- CHALLENGE ----------------

# 9. Distance to nearest zero - O(rows * cols). Multi-source BFS from ALL
#    zeros: the first time BFS reaches a cell is its shortest distance.
def nearest_zero(mat):
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    q = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                q.append((r, c))
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS4:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


# 10. Open the lock - BFS over the 10^4 possible states.
#     Each state has 8 neighbours (4 wheels x up/down). Deadends start "seen"
#     so BFS never enters them.
def open_lock(deadends, target):
    seen = set(deadends)
    if "0000" in seen:
        return -1
    seen.add("0000")
    q = deque([("0000", 0)])
    while q:
        state, moves = q.popleft()
        if state == target:
            return moves
        for i in range(4):
            digit = int(state[i])
            for step in (1, -1):
                nxt = state[:i] + str((digit + step) % 10) + state[i + 1:]
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, moves + 1))
    return -1


# 11. Longest subarray with max - min <= limit - O(n).
#     A decreasing deque gives the window max, an increasing one the min.
#     Shrink from the left while the window is invalid.
def longest_within_limit(nums, limit):
    maxq, minq = deque(), deque()
    left = best = 0
    for right, x in enumerate(nums):
        while maxq and nums[maxq[-1]] < x:
            maxq.pop()
        maxq.append(right)
        while minq and nums[minq[-1]] > x:
            minq.pop()
        minq.append(right)
        while nums[maxq[0]] - nums[minq[0]] > limit:
            left += 1
            if maxq[0] < left:
                maxq.popleft()
            if minq[0] < left:
                minq.popleft()
        best = max(best, right - left + 1)
    return best


# 12. Shortest subarray with sum >= k (negatives allowed) - O(n).
#     prefix[j] - prefix[i] >= k. Keep candidate starts i in a deque with
#     INCREASING prefix values:
#       - front: once it works for j, no later j can give a shorter answer
#         with that start, so record and pop it.
#       - back: a start with a prefix >= prefix[j] is worse than j itself
#         (larger prefix AND further left), so drop it.
def shortest_subarray_at_least_k(nums, k):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    best = float("inf")
    dq = deque()
    for j, p in enumerate(prefix):
        while dq and p - prefix[dq[0]] >= k:
            best = min(best, j - dq.popleft())
        while dq and prefix[dq[-1]] >= p:
            dq.pop()
        dq.append(j)
    return best if best != float("inf") else -1


if __name__ == "__main__":
    run_tests(TESTS, globals())