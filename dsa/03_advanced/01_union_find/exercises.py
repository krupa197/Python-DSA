"""
UNION-FIND - EXERCISES
======================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
On every problem ask: "are things being MERGED into groups, and do I only
need to know WHICH group something is in?" If yes, think union-find.

DSU template (memorize it):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]     # path halving
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb: return False
        parent[ra] = rb
        return True

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Build a DSU for items 0..n-1:
#      find(x) -> root,  union(a, b) -> True if two groups were merged,
#      False if a and b were already together,
#      connected(a, b) -> bool,  count() -> number of groups.
#    Target: almost O(1) per operation.
#    Hint 1: parent list + a component counter that drops on every real merge.
#    Hint 2: add union by size AND path compression.
class DSU:
    def __init__(self, n):
        pass

    def find(self, x):
        raise NotImplementedError

    def union(self, a, b):
        raise NotImplementedError

    def connected(self, a, b):
        raise NotImplementedError

    def count(self):
        raise NotImplementedError


# 2. Number of provinces. is_connected[i][j] == 1 means city i and j are
#    directly connected. A province is a group of connected cities.
#    count_provinces([[1,1,0],[1,1,0],[0,0,1]]) -> 2
#    Hint 1: union i and j for every 1 in the matrix (j > i is enough).
def count_provinces(is_connected):
    raise NotImplementedError


# 3. A tree on nodes 1..n got ONE extra edge. Return the edge that can be
#    removed to make it a tree again; if several, the one appearing LAST.
#    redundant_connection([[1,2],[1,3],[2,3]]) -> [2, 3]
#    Hint 1: process edges in order; the first edge joining two nodes that
#            are ALREADY connected closes the cycle.
def redundant_connection(edges):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Accounts merge. Each account = [name, email1, email2, ...]. Two accounts
#    belong to the same person if they share ANY email. Return one account per
#    person: [name, sorted emails...]. The accounts may be in any order.
#    Hint 1: union all emails inside each account (e.g. with the first one).
#    Hint 2: then group emails by their root; the name comes from any account.
def accounts_merge(accounts):
    raise NotImplementedError


# 5. Equations like "a==b" and "x!=y" (single lowercase letters).
#    Can all of them be true at the same time?
#    equations_possible(["a==b", "b!=a"]) -> False
#    Hint 1: two passes. First union every "==".
#    Hint 2: then every "!=" must have its two letters in DIFFERENT groups.
def equations_possible(equations):
    raise NotImplementedError


# 6. Islands appearing over time. An m x n grid starts as water; positions[i]
#    turns one cell into land. Return the number of islands after each step.
#    num_islands_ii(3, 3, [[0,0],[0,1],[1,2],[2,1]]) -> [1, 1, 2, 3]
#    Target: almost O(1) per position (a BFS after each step is too slow).
#    Hint 1: a new land cell adds 1 island, then each union with a land
#            neighbour removes 1.
#    Hint 2: the same position can appear twice - don't count it again.
def num_islands_ii(m, n, positions):
    raise NotImplementedError


# 7. Minimum cost to connect all points; the cost of an edge is the Manhattan
#    distance |x1 - x2| + |y1 - y2|.
#    min_cost_connect_points([[0,0],[2,2],[3,10],[5,2],[7,0]]) -> 20
#    Hint 1: it is a minimum spanning tree on the complete graph.
#    Hint 2: Kruskal: build all pairs, sort by cost, union while it joins
#            different groups; stop after n - 1 edges.
def min_cost_connect_points(points):
    raise NotImplementedError


# 8. logs[i] = [time, a, b]: a and b became friends at that time. Friendship
#    is transitive. Earliest time when all n people are acquainted, or -1.
#    earliest_acq([[0,2,0],[1,0,1],[3,0,3],[4,1,2],[7,3,1]], 4) -> 3
#    Hint 1: sort the logs by time.
#    Hint 2: the answer is the moment the component count reaches 1.
def earliest_acq(logs, n):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. You may swap s[a] and s[b] for any pair [a, b] in pairs, any number of
#    times. Return the lexicographically smallest string you can reach.
#    smallest_string_with_swaps("dcab", [[0,3],[1,2]]) -> "bacd"
#    Hint 1: swaps are transitive: inside a connected group of indexes you can
#            arrange the characters in ANY order.
#    Hint 2: for each group, sort its indexes and sort its characters, then
#            put the smallest character at the smallest index.
def smallest_string_with_swaps(s, pairs):
    raise NotImplementedError


# 10. Stones on a 2D grid; a stone can be removed if another stone shares its
#     row or column. Maximum number of stones you can remove?
#     remove_stones([[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]) -> 5
#     Hint 1: stones sharing a row or column form groups; every group can be
#             reduced to ONE stone.
#     Hint 2: answer = number of stones - number of groups. Trick: union the
#             ROW x with the COLUMN y (use keys like ("r", x) and ("c", y)).
def remove_stones(stones):
    raise NotImplementedError


# 11. Evaluate division. equations[i] = [a, b] with values[i] = a / b.
#     For each query [x, y] return x / y, or -1.0 if it can't be determined
#     (unknown variable or no connection).
#     calc_equation([["a","b"],["b","c"]], [2.0, 3.0], [["a","c"],["b","a"]]) -> [6.0, 0.5]
#     Hint 1: WEIGHTED union-find: keep weight[x] = x / parent[x].
#     Hint 2: find(x) returns (root, x / root), multiplying weights on the way
#             up. Then x / y = (x / root) / (y / root) when the roots match.
def calc_equation(equations, values, queries):
    raise NotImplementedError


# 12. Swim in rising water. grid[r][c] is a distinct elevation (all values
#     0..n*n-1). At time t you can swim through cells with elevation <= t.
#     Least time to get from (0, 0) to (n-1, n-1)?
#     swim_in_water([[0, 2], [1, 3]]) -> 3
#     Hint 1: as t grows, cells "switch on" one at a time, in elevation order.
#     Hint 2: switch on the cell with elevation t, union it with switched-on
#             neighbours; the first t where the corners are connected wins.
#             (Dijkstra / binary search + BFS also work - try them later!)
def swim_in_water(grid):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _dsu(cls):
    d = cls(5)
    out = [d.union(0, 1), d.union(1, 0), d.connected(0, 1), d.connected(0, 2)]
    out += [d.union(2, 3), d.union(1, 3), d.connected(0, 2), d.count()]
    return out


def _big_dsu(cls):
    d = cls(100_000)
    for i in range(99_999):
        d.union(i, i + 1)
    return d.connected(0, 99_999), d.count()


def _norm_accounts(accounts):
    return sorted(accounts)


ACCOUNTS = [
    ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
    ["John", "johnsmith@mail.com", "john00@mail.com"],
    ["Mary", "mary@mail.com"],
    ["John", "johnnybravo@mail.com"],
]
SWIM = [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]

TESTS = {
    "DSU": [
        ("union / connected / count", _dsu, [True, False, True, False, True, True, True, 2]),
        ("100,000 unions in a chain (must be fast)", _big_dsu, (True, 1)),
    ],
    "count_provinces": [
        ("two provinces", lambda f: f([[1, 1, 0], [1, 1, 0], [0, 0, 1]]), 2),
        ("all separate", lambda f: f([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), 3),
        ("chain", lambda f: f([[1, 1, 0], [1, 1, 1], [0, 1, 1]]), 1),
    ],
    "redundant_connection": [
        ("triangle", lambda f: f([[1, 2], [1, 3], [2, 3]]), [2, 3]),
        ("square + tail", lambda f: f([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]), [1, 4]),
    ],
    "accounts_merge": [
        ("example", lambda f: _norm_accounts(f(ACCOUNTS)),
         sorted([["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
                 ["Mary", "mary@mail.com"], ["John", "johnnybravo@mail.com"]])),
        ("chain through a middle account",
         lambda f: _norm_accounts(f([["A", "a@x", "b@x"], ["A", "c@x"], ["A", "b@x", "c@x"]])),
         [["A", "a@x", "b@x", "c@x"]]),
    ],
    "equations_possible": [
        ("a==b, b!=a", lambda f: f(["a==b", "b!=a"]), False),
        ("b==a, a==b", lambda f: f(["b==a", "a==b"]), True),
        ("a==b, b!=c, c==a", lambda f: f(["a==b", "b!=c", "c==a"]), False),
        ("c==c, b==d, x!=z", lambda f: f(["c==c", "b==d", "x!=z"]), True),
        ("a!=a", lambda f: f(["a!=a"]), False),
    ],
    "num_islands_ii": [
        ("3x3 example", lambda f: f(3, 3, [[0, 0], [0, 1], [1, 2], [2, 1]]), [1, 1, 2, 3]),
        ("merge two islands", lambda f: f(1, 3, [[0, 0], [0, 2], [0, 1]]), [1, 2, 1]),
        ("same cell twice", lambda f: f(1, 2, [[0, 0], [0, 0]]), [1, 1]),
    ],
    "min_cost_connect_points": [
        ("example", lambda f: f([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]), 20),
        ("three points", lambda f: f([[3, 12], [-2, 5], [-4, 1]]), 18),
        ("single point", lambda f: f([[0, 0]]), 0),
    ],
    "earliest_acq": [
        ("n=4", lambda f: f([[0, 2, 0], [1, 0, 1], [3, 0, 3], [4, 1, 2], [7, 3, 1]], 4), 3),
        ("unsorted logs", lambda f: f([[9, 3, 0], [0, 2, 1], [8, 0, 1], [1, 3, 2], [2, 2, 0], [3, 3, 1]], 4), 2),
        ("never", lambda f: f([[1, 0, 1]], 3), -1),
    ],
    "smallest_string_with_swaps": [
        ("dcab, 2 pairs", lambda f: f("dcab", [[0, 3], [1, 2]]), "bacd"),
        ("dcab, 3 pairs", lambda f: f("dcab", [[0, 3], [1, 2], [0, 2]]), "abcd"),
        ("cba, chain", lambda f: f("cba", [[0, 1], [1, 2]]), "abc"),
        ("no pairs", lambda f: f("zyx", []), "zyx"),
    ],
    "remove_stones": [
        ("six stones", lambda f: f([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]), 5),
        ("five stones", lambda f: f([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]), 3),
        ("one stone", lambda f: f([[0, 0]]), 0),
    ],
    "calc_equation": [
        ("example", lambda f: [round(x, 5) for x in f(
            [["a", "b"], ["b", "c"]], [2.0, 3.0],
            [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])],
         [6.0, 0.5, -1.0, 1.0, -1.0]),
        ("two groups", lambda f: [round(x, 5) for x in f(
            [["a", "b"], ["c", "d"]], [2.0, 4.0], [["a", "b"], ["d", "c"], ["a", "d"]])],
         [2.0, 0.25, -1.0]),
    ],
    "swim_in_water": [
        ("2x2", lambda f: f([[0, 2], [1, 3]]), 3),
        ("5x5 spiral", lambda f: f(SWIM), 16),
        ("1x1", lambda f: f([[0]]), 0),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())