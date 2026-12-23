"""
UNION-FIND - SOLUTIONS (look only after trying exercises.py!)
=============================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import defaultdict

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. DSU with union by size + path compression - O(alpha(n)) per operation.
#    The iterative find avoids Python's recursion limit on long chains.
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:          # point the whole path at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra                   # small tree under big tree
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def count(self):
        return self.groups


class KeyDSU:
    """Same idea for any hashable keys (strings, tuples)."""

    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        return True


# 2. Provinces - O(n^2) to read the matrix. Union every connected pair.
def count_provinces(is_connected):
    n = len(is_connected)
    d = DSU(n)
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j]:
                d.union(i, j)
    return d.count()


# 3. Redundant connection - O(n). The first edge whose ends are already
#    connected closes the cycle (and it is the last edge of that cycle).
def redundant_connection(edges):
    d = DSU(len(edges) + 1)
    for a, b in edges:
        if not d.union(a, b):
            return [a, b]
    return []


# ---------------- CORE ----------------

# 4. Accounts merge - nodes are EMAILS. All emails of one account are united
#    with its first email; shared emails then link accounts together.
def accounts_merge(accounts):
    d = KeyDSU()
    owner = {}
    for name, *emails in accounts:
        for e in emails:
            owner[e] = name
            d.union(e, emails[0])
    groups = defaultdict(list)
    for e in owner:
        groups[d.find(e)].append(e)
    return [[owner[root]] + sorted(emails) for root, emails in groups.items()]


# 5. Equations - two passes: equalities build the groups, then every
#    inequality must cross two DIFFERENT groups.
def equations_possible(equations):
    d = DSU(26)
    idx = lambda ch: ord(ch) - ord("a")   # noqa: E731
    for eq in equations:
        if eq[1] == "=":
            d.union(idx(eq[0]), idx(eq[3]))
    return all(not d.connected(idx(eq[0]), idx(eq[3])) for eq in equations if eq[1] == "!")


# 6. Islands over time - O(k * alpha) for k positions.
#    New land = +1 island; every merge with a land neighbour = -1.
def num_islands_ii(m, n, positions):
    d = DSU(m * n)
    land = set()
    islands = 0
    out = []
    for r, c in positions:
        if (r, c) not in land:
            land.add((r, c))
            islands += 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if (nr, nc) in land and d.union(r * n + c, nr * n + nc):
                    islands -= 1
        out.append(islands)
    return out


# 7. Min cost to connect points - Kruskal on all O(n^2) pairs.
#    O(n^2 log n). (Prim's with a heap is a good alternative to try.)
def min_cost_connect_points(points):
    n = len(points)
    edges = []
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            edges.append((abs(x1 - x2) + abs(y1 - y2), i, j))
    edges.sort()
    d = DSU(n)
    total = used = 0
    for w, i, j in edges:
        if d.union(i, j):
            total += w
            used += 1
            if used == n - 1:
                break
    return total


# 8. Earliest moment everyone is acquainted - sort by time, stop when the
#    component count reaches 1.
def earliest_acq(logs, n):
    d = DSU(n)
    for t, a, b in sorted(logs):
        d.union(a, b)
        if d.count() == 1:
            return t
    return -1


# ---------------- CHALLENGE ----------------

# 9. Smallest string with swaps - O(n log n).
#    Inside one connected group, any permutation is reachable, so give the
#    group's sorted characters to its sorted indexes.
def smallest_string_with_swaps(s, pairs):
    d = DSU(len(s))
    for a, b in pairs:
        d.union(a, b)
    groups = defaultdict(list)
    for i in range(len(s)):
        groups[d.find(i)].append(i)
    out = list(s)
    for idxs in groups.values():
        chars = sorted(s[i] for i in idxs)
        for i, ch in zip(sorted(idxs), chars):
            out[i] = ch
    return "".join(out)


# 10. Remove stones - every stone joins its ROW node with its COLUMN node.
#     Each connected group can be removed down to one stone,
#     so the answer = stones - groups.
def remove_stones(stones):
    d = KeyDSU()
    for x, y in stones:
        d.union(("r", x), ("c", y))
    roots = {d.find(("r", x)) for x, _ in stones}
    return len(stones) - len(roots)


# 11. Evaluate division - WEIGHTED union-find.
#     weight[x] = x / parent[x]. find(x) returns (root, x / root), multiplying
#     the weights along the path (and compressing it).
#     union(a, b, v) where a / b = v: hang root_a under root_b with
#     weight root_a / root_b = v * (b / root_b) / (a / root_a).
def calc_equation(equations, values, queries):
    parent, weight = {}, {}

    def find(x):
        if parent[x] != x:
            root, w = find(parent[x])          # w = parent / root
            parent[x] = root
            weight[x] *= w                     # x / root
        return parent[x], weight[x]

    for (a, b), v in zip(equations, values):
        for x in (a, b):
            if x not in parent:
                parent[x], weight[x] = x, 1.0
        ra, wa = find(a)
        rb, wb = find(b)
        if ra != rb:
            parent[ra] = rb
            weight[ra] = v * wb / wa

    out = []
    for x, y in queries:
        if x not in parent or y not in parent:
            out.append(-1.0)
            continue
        rx, wx = find(x)
        ry, wy = find(y)
        out.append(wx / wy if rx == ry else -1.0)
    return out


# 12. Swim in rising water - O(n^2 * alpha). Switch cells on in elevation
#     order; the first time both corners share a group is the answer.
def swim_in_water(grid):
    n = len(grid)
    where = [None] * (n * n)
    for r in range(n):
        for c in range(n):
            where[grid[r][c]] = (r, c)
    d = DSU(n * n)
    on = [[False] * n for _ in range(n)]
    for t in range(n * n):
        r, c = where[t]
        on[r][c] = True
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and on[nr][nc]:
                d.union(r * n + c, nr * n + nc)
        if on[0][0] and on[n - 1][n - 1] and d.connected(0, n * n - 1):
            return t
    return -1


if __name__ == "__main__":
    run_tests(TESTS, globals())