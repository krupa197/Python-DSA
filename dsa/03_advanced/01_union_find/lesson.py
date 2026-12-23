"""
DSA LEVEL 3 - TOPIC 1: UNION-FIND (DISJOINT SET UNION, DSU)
===========================================================
Run:  python lesson.py

Prerequisite: 04_graphs.

Contents
  1. The problem: groups that keep merging
  2. Naive version (and why it is slow)
  3. Optimization 1: union by size / rank
  4. Optimization 2: path compression
  5. The full DSU class (with component count and sizes)
  6. Pattern: counting connected components
  7. Pattern: detecting a cycle / redundant edge
  8. Pattern: Kruskal's minimum spanning tree
  9. Pattern: union-find over non-integer keys (strings, grid cells)
 10. When to use DSU instead of BFS/DFS
"""

# =================================================================
# 1. THE PROBLEM
# =================================================================
# You have n items. Edges arrive ONE BY ONE ("a and b are connected").
# At any moment you want to ask: "are x and y in the same group?"
# Running a BFS after every edge costs O(V + E) each time - too slow.
#
# Union-Find answers both operations in almost O(1):
#   find(x)      -> the REPRESENTATIVE (root) of x's group
#   union(a, b)  -> merge the groups of a and b
# Two items are connected  <=>  find(a) == find(b).
#
# Each group is stored as a tree of parent pointers; the root represents it.
#   parent = [0, 0, 1, 3, 3]
#     0 <- 1 <- 2        group {0, 1, 2}, root 0
#     3 <- 4             group {3, 4},    root 3


# =================================================================
# 2. NAIVE VERSION
# =================================================================
class NaiveDSU:
    def __init__(self, n):
        self.parent = list(range(n))       # everyone starts as their own root

    def find(self, x):
        while self.parent[x] != x:         # walk up to the root
            x = self.parent[x]
        return x

    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)


def depth(dsu, x):
    d = 0
    while dsu.parent[x] != x:
        x = dsu.parent[x]
        d += 1
    return d


print("=== 2. Naive DSU ===")
naive = NaiveDSU(1000)
for i in range(999):
    naive.union(i, i + 1)                 # always hangs the old root under a new one
print("after 999 unions in a row, depth of node 0 =", depth(naive, 0), "-> find is O(n)")


# =================================================================
# 3 + 4. THE TWO OPTIMIZATIONS
# =================================================================
# UNION BY SIZE: hang the SMALLER tree under the bigger one. A node's depth
#   only grows when its tree at least doubles in size, so depth <= log2(n).
# PATH COMPRESSION: during find, point every node on the path straight at
#   the root. The next find on those nodes is a single step.
# Together: each operation costs O(alpha(n)) amortized, where alpha is the
# inverse Ackermann function - at most 4 for any n you will ever see.
# In practice: "constant time".


# =================================================================
# 5. THE FULL DSU
# =================================================================
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:      # path compression (iterative)
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                   # already in the same group
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra                # ra is the bigger tree
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def group_size(self, x):
        return self.size[self.find(x)]


print("\n=== 5. Full DSU ===")
d = DSU(1000)
for i in range(999):
    d.union(i, i + 1)
d.find(0)
print("same 999 unions, depth of node 0 =", depth(d, 0), "| components:", d.components)

d = DSU(6)
for a, b in [(0, 1), (1, 2), (3, 4)]:
    d.union(a, b)
print("connected(0, 2):", d.connected(0, 2), "| connected(0, 3):", d.connected(0, 3))
print("components:", d.components, "| size of 0's group:", d.group_size(0))


# =================================================================
# 6. COUNTING COMPONENTS
# =================================================================
def count_components(n, edges):
    d = DSU(n)
    for a, b in edges:
        d.union(a, b)
    return d.components


print("\n=== 6. Components ===")
print("count_components(5, [[0,1],[1,2],[3,4]]) =", count_components(5, [[0, 1], [1, 2], [3, 4]]))


# =================================================================
# 7. CYCLE DETECTION / REDUNDANT EDGE (undirected)
# =================================================================
# Adding edge (a, b) when a and b are ALREADY connected closes a cycle.
def redundant_edge(edges):
    d = DSU(len(edges) + 1)
    for a, b in edges:
        if not d.union(a, b):
            return [a, b]
    return []


print("\n=== 7. Redundant edge ===")
print("redundant_edge([[1,2],[1,3],[2,3]]) =", redundant_edge([[1, 2], [1, 3], [2, 3]]))


# =================================================================
# 8. KRUSKAL'S MINIMUM SPANNING TREE
# =================================================================
# Connect all nodes with the smallest total edge weight.
# Greedy: sort edges by weight; take an edge if it joins two DIFFERENT groups
# (i.e. it does not create a cycle). Stop after n - 1 edges.
# O(E log E) for the sort; the DSU part is almost free.
def kruskal(n, weighted_edges):
    d = DSU(n)
    total, used = 0, []
    for w, a, b in sorted((w, a, b) for a, b, w in weighted_edges):
        if d.union(a, b):
            total += w
            used.append((a, b, w))
            if len(used) == n - 1:
                break
    return total, used


print("\n=== 8. Kruskal MST ===")
edges = [(0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2), (2, 3, 4), (3, 4, 2)]
print("kruskal:", kruskal(5, edges))


# =================================================================
# 9. NON-INTEGER KEYS
# =================================================================
# Map each key to an index first, or use dicts for parent/size.
class DictDSU:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # "path halving"
            x = self.parent[x]
        return x

    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)


print("\n=== 9. String keys ===")
dd = DictDSU()
for a, b in [("alice", "bob"), ("bob", "carol"), ("dave", "erin")]:
    dd.union(a, b)
print("alice ~ carol:", dd.find("alice") == dd.find("carol"),
      "| alice ~ dave:", dd.find("alice") == dd.find("dave"))
# Grid cells: index = r * cols + c turns (r, c) into one integer.


# =================================================================
# 10. DSU OR BFS/DFS?
# =================================================================
#   edges arrive over time, queries in between     -> DSU
#   "does this edge create a cycle?" (undirected)  -> DSU
#   minimum spanning tree                          -> Kruskal + DSU
#   "group equal things" (accounts, equations)     -> DSU
#   need actual PATHS or DISTANCES                 -> BFS / DFS (DSU can't)
#   DIRECTED graphs, edge deletions                -> DSU does NOT fit
print("\nDone. Now open exercises.py!")