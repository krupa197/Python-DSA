"""
QUEUES - EXERCISES
==================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
Ask yourself: "must things be handled in the ORDER they arrived / were found?"
If yes, think queue. "Fewest steps" in a grid or graph almost always means BFS.

BFS template (memorize it):
    q = deque([start]); seen = {start}
    while q:
        node = q.popleft()
        for nxt in neighbours(node):
            if nxt not in seen:
                seen.add(nxt)          # mark when PUSHING
                q.append(nxt)

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys
from collections import deque  # noqa: F401  (you will want this)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. RecentCounter: ping(t) records a request at time t (t always increases)
#    and returns how many requests happened in [t - 3000, t].
#    pings 1, 100, 3001, 3002 -> 1, 2, 3, 3
#    Hint 1: keep the times in a queue.
#    Hint 2: pop old times from the FRONT before counting.
class RecentCounter:
    def __init__(self):
        pass

    def ping(self, t):
        raise NotImplementedError


# 2. A queue built from TWO stacks (Python lists, only append / pop / [-1]).
#    push(x), pop() -> front value, peek() -> front value, empty() -> bool
#    Target: amortized O(1) per operation.
#    Hint 1: one stack for incoming items, one for outgoing.
#    Hint 2: only pour incoming into outgoing when outgoing is EMPTY.
class MyQueue:
    def __init__(self):
        pass

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def empty(self):
        raise NotImplementedError


# 3. People stand in a line; tickets[i] = how many tickets person i wants.
#    Buying one ticket takes 1 second, then that person goes to the back of
#    the line (or leaves if done). How many seconds until person k is done?
#    time_to_buy([2, 3, 2], 2) -> 6
#    Hint 1: simulate it with a deque of (index, tickets_left).
#    Hint 2 (O(n)): person i ahead of k buys min(t_i, t_k) tickets;
#            behind k, min(t_i, t_k - 1).
def time_to_buy(tickets, k):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Circular queue with a fixed capacity k (use a list of size k, no deque).
#    enqueue(x) -> bool (False if full)    dequeue() -> bool (False if empty)
#    front() / rear() -> value, or -1 if empty
#    is_empty() / is_full() -> bool
#    Hint 1: store a 'front' index and a 'size'.
#    Hint 2: the back slot is (front + size) % k; rear is (front + size - 1) % k.
class MyCircularQueue:
    def __init__(self, k):
        pass

    def enqueue(self, x):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError

    def front(self):
        raise NotImplementedError

    def rear(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def is_full(self):
        raise NotImplementedError


# 5. Number of islands. grid is a list of strings of "1" (land) and "0" (water).
#    Land cells connect up/down/left/right.
#    num_islands(["11000", "11000", "00100", "00011"]) -> 3
#    Hint 1: every time you find unvisited land, that's a new island.
#    Hint 2: BFS from it to mark the whole island as visited.
def num_islands(grid):
    raise NotImplementedError


# 6. Rotting oranges. 0 = empty, 1 = fresh, 2 = rotten. Every minute, rotten
#    oranges rot their 4 neighbours. Minutes until no fresh orange is left,
#    or -1 if impossible.
#    oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]) -> 4
#    Hint 1: start BFS from ALL rotten oranges at once (multi-source BFS).
#    Hint 2: process level by level; each level is one minute. Count the fresh ones.
def oranges_rotting(grid):
    raise NotImplementedError


# 7. Shortest clear path in an n x n binary grid from top-left to bottom-right,
#    moving in 8 directions through 0-cells. Return the number of CELLS on the
#    path, or -1.
#    shortest_path_binary([[0,0,0],[1,1,0],[1,1,0]]) -> 4
#    Hint 1: if the start or the end is 1, the answer is -1.
#    Hint 2: BFS storing (row, col, path_length).
def shortest_path_binary(grid):
    raise NotImplementedError


# 8. Maximum of every window of size k.
#    window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) -> [3, 3, 5, 5, 6, 7]
#    Target: O(n).
#    Hint 1: keep a deque of indexes with DECREASING values.
#    Hint 2: the front is the max; drop it when it leaves the window.
def window_max(nums, k):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. For each cell of a 0/1 matrix, the distance to the nearest 0
#    (up/down/left/right steps). Return a new matrix.
#    nearest_zero([[0,0,0],[0,1,0],[1,1,1]]) -> [[0,0,0],[0,1,0],[1,2,1]]
#    Target: O(rows * cols).
#    Hint 1: BFS from every 1 separately is too slow.
#    Hint 2: BFS from ALL the zeros at once, like the rotting oranges.
def nearest_zero(mat):
    raise NotImplementedError


# 10. Open the lock. 4 wheels show "0000". One move turns one wheel by one
#     (9 -> 0 and 0 -> 9 wrap). Never step on a deadend. Fewest moves to
#     reach target, or -1.
#     open_lock(["0201","0101","0102","1212","2002"], "0202") -> 6
#     Hint 1: each lock state is a NODE; it has 8 neighbours.
#     Hint 2: BFS over states; put the deadends in the 'seen' set from the
#             start. If "0000" itself is a deadend, return -1.
def open_lock(deadends, target):
    raise NotImplementedError


# 11. Longest subarray where (max - min) <= limit.
#     longest_within_limit([10, 1, 2, 4, 7, 2], 5) -> 4    ([2, 4, 7, 2])
#     Target: O(n).
#     Hint 1: variable sliding window; you need the window max AND min fast.
#     Hint 2: two monotonic deques: one decreasing (max), one increasing (min).
def longest_within_limit(nums, limit):
    raise NotImplementedError


# 12. Shortest subarray with sum >= k. Numbers can be NEGATIVE. -1 if none.
#     shortest_subarray_at_least_k([2, -1, 2], 3) -> 3
#     Target: O(n).
#     Hint 1: with negatives, a plain sliding window fails. Use prefix sums:
#             sum(i..j-1) = P[j] - P[i].
#     Hint 2: deque of prefix indexes with INCREASING prefix values.
#             While P[j] - P[front] >= k: record j - front, popleft.
#             While P[back] >= P[j]: pop the back (it can never be a better start).
def shortest_subarray_at_least_k(nums, k):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _recent(cls):
    rc = cls()
    return [rc.ping(t) for t in (1, 100, 3001, 3002)]


def _my_queue(cls):
    q = cls()
    q.push(1)
    q.push(2)
    out = [q.peek(), q.pop(), q.empty()]
    q.push(3)
    out += [q.pop(), q.pop(), q.empty()]
    return out


def _circular(cls):
    q = cls(3)
    out = [q.front(), q.enqueue(1), q.enqueue(2), q.enqueue(3), q.enqueue(4),
           q.rear(), q.is_full(), q.dequeue(), q.enqueue(4), q.rear(), q.front()]
    q.dequeue()
    q.dequeue()
    q.dequeue()
    out += [q.is_empty(), q.dequeue(), q.rear()]
    return out


TESTS = {
    "RecentCounter": [
        ("pings 1,100,3001,3002", _recent, [1, 2, 3, 3]),
    ],
    "MyQueue": [
        ("push/pop/peek/empty", _my_queue, [1, 1, False, 2, 3, True]),
    ],
    "time_to_buy": [
        ("[2,3,2], 2", lambda f: f([2, 3, 2], 2), 6),
        ("[5,1,1,1], 0", lambda f: f([5, 1, 1, 1], 0), 8),
        ("[1], 0", lambda f: f([1], 0), 1),
    ],
    "MyCircularQueue": [
        ("capacity 3 sequence", _circular,
         [-1, True, True, True, False, 3, True, True, True, 4, 2, True, False, -1]),
    ],
    "num_islands": [
        ("one island", lambda f: f(["11110", "11010", "11000", "00000"]), 1),
        ("three islands", lambda f: f(["11000", "11000", "00100", "00011"]), 3),
        ("all water", lambda f: f(["000"]), 0),
    ],
    "oranges_rotting": [
        ("example", lambda f: f([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4),
        ("impossible", lambda f: f([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1),
        ("no fresh", lambda f: f([[0, 2]]), 0),
    ],
    "shortest_path_binary": [
        ("2x2 diagonal", lambda f: f([[0, 1], [1, 0]]), 2),
        ("3x3", lambda f: f([[0, 0, 0], [1, 1, 0], [1, 1, 0]]), 4),
        ("blocked start", lambda f: f([[1, 0, 0], [1, 1, 0], [1, 1, 0]]), -1),
    ],
    "window_max": [
        ("example", lambda f: f([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
        ("[1], 1", lambda f: f([1], 1), [1]),
        ("[9,8,7], 2", lambda f: f([9, 8, 7], 2), [9, 8]),
    ],
    "nearest_zero": [
        ("3x3", lambda f: f([[0, 0, 0], [0, 1, 0], [1, 1, 1]]), [[0, 0, 0], [0, 1, 0], [1, 2, 1]]),
        ("one zero", lambda f: f([[1, 1, 0]]), [[2, 1, 0]]),
    ],
    "open_lock": [
        ("example", lambda f: f(["0201", "0101", "0102", "1212", "2002"], "0202"), 6),
        ("wrap 0->9", lambda f: f(["8888"], "0009"), 1),
        ("start is dead", lambda f: f(["0000"], "8888"), -1),
    ],
    "longest_within_limit": [
        ("[8,2,4,7], 4", lambda f: f([8, 2, 4, 7], 4), 2),
        ("[10,1,2,4,7,2], 5", lambda f: f([10, 1, 2, 4, 7, 2], 5), 4),
        ("[4,2,2,2,4,4,2,2], 0", lambda f: f([4, 2, 2, 2, 4, 4, 2, 2], 0), 3),
    ],
    "shortest_subarray_at_least_k": [
        ("[1], 1", lambda f: f([1], 1), 1),
        ("[1,2], 4", lambda f: f([1, 2], 4), -1),
        ("[2,-1,2], 3", lambda f: f([2, -1, 2], 3), 3),
        ("[84,-37,32,40,95], 167", lambda f: f([84, -37, 32, 40, 95], 167), 3),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())