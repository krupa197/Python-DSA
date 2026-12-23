"""
DSA LEVEL 2 - TOPIC 4: GRAPHS
=============================
Run:  python lesson.py

Prerequisite: 03_hash_tables, 05_stacks, 06_queues, 01_binary_trees.

Contents
  1. Vocabulary (vertex, edge, directed, weighted, ...)
  2. Representations: edge list, adjacency list, adjacency matrix, grid
  3. DFS (recursive and iterative)
  4. BFS and shortest paths in unweighted graphs
  5. Pattern: connected components
  6. Pattern: cycle detection (undirected and directed)
  7. Pattern: topological sort (Kahn's algorithm)
  8. Pattern: bipartite check (2-coloring)
  9. Pattern: Dijkstra (shortest paths with weights)
 10. Pattern: grids are graphs
 11. How to recognize which pattern to use
"""
import heapq
from collections import defaultdict, deque

# =================================================================
# 1. VOCABULARY
# =================================================================
#   vertex (node) : a thing          edge : a connection between two things
#   undirected    : A - B works both ways (friendship)
#   directed      : A -> B one way only (follows, prerequisites)
#   weighted      : each edge has a cost (distance, time)
#   degree        : number of edges at a node (in-degree / out-degree if directed)
#   path / cycle  : a walk along edges / a path that returns to its start
#   connected     : every node can reach every other node
#   DAG           : Directed Acyclic Graph (no cycles) - e.g. task dependencies
#   V = number of vertices, E = number of edges
#
# A tree is a special graph: connected, undirected, no cycles, E = V - 1.

# =================================================================
# 2. REPRESENTATIONS
# =================================================================
print("=== 2. Representations ===")
n = 5
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]        # EDGE LIST (input format)

adj = defaultdict(list)                                  # ADJACENCY LIST (use this!)
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)                                     # undirected: both ways
print("adjacency list:", dict(adj))

matrix = [[0] * n for _ in range(n)]                     # ADJACENCY MATRIX
for u, v in edges:
    matrix[u][v] = matrix[v][u] = 1
print("matrix row 3:", matrix[3])
#                     memory     "is u-v an edge?"   "list neighbours of u"
#   adjacency list    O(V + E)   O(deg u)            O(deg u)
#   adjacency matrix  O(V^2)     O(1)                O(V)
# Most interview graphs are SPARSE (E much smaller than V^2): use the list.

# =================================================================
# 3. DFS
# =================================================================
# Go as DEEP as possible, then backtrack. A 'seen' set prevents infinite
# loops, because graphs (unlike trees) can have cycles.
# Time O(V + E): every node and every edge is handled once.
print("\n=== 3. DFS ===")


def dfs_recursive(start):
    seen, order = set(), []

    def visit(u):
        seen.add(u)
        order.append(u)
        for v in adj[u]:
            if v not in seen:
                visit(v)

    visit(start)
    return order


def dfs_iterative(start):
    seen, order, stack = set(), [], [start]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        for v in reversed(adj[u]):
            if v not in seen:
                stack.append(v)
    return order


print("dfs_recursive(0):", dfs_recursive(0))
print("dfs_iterative(0):", dfs_iterative(0))

# =================================================================
# 4. BFS = SHORTEST PATH WHEN EVERY EDGE COSTS 1
# =================================================================
print("\n=== 4. BFS shortest path ===")


def bfs_path(start, goal):
    parent = {start: None}            # doubles as the 'seen' set
    q = deque([start])
    while q:
        u = q.popleft()
        if u == goal:
            path = []
            while u is not None:      # walk the parents back to the start
                path.append(u)
                u = parent[u]
            return path[::-1]
        for v in adj[u]:
            if v not in parent:
                parent[v] = u
                q.append(v)
    return None


print("bfs_path(0, 4):", bfs_path(0, 4))

# =================================================================
# 5. CONNECTED COMPONENTS
# =================================================================
# Start a traversal from every node not yet seen. Each start = a new component.
print("\n=== 5. Components ===")


def components(n, edge_list):
    g = defaultdict(list)
    for u, v in edge_list:
        g[u].append(v)
        g[v].append(u)
    seen, comps = set(), []
    for s in range(n):
        if s in seen:
            continue
        comp, stack = [], [s]
        seen.add(s)
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in g[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        comps.append(sorted(comp))
    return comps


print("components:", components(7, [(0, 1), (1, 2), (3, 4), (5, 5)]))

# =================================================================
# 6. CYCLE DETECTION
# =================================================================
# UNDIRECTED: a cycle exists if DFS reaches an already-seen node that is not
# the node we just came from (the parent).
# DIRECTED: use 3 colours. WHITE = unvisited, GRAY = on the current DFS path,
# BLACK = finished. Reaching a GRAY node = an edge back into our own path = cycle.
print("\n=== 6. Cycle detection ===")


def has_cycle_undirected(n, edge_list):
    g = defaultdict(list)
    for u, v in edge_list:
        g[u].append(v)
        g[v].append(u)
    seen = set()

    def dfs(u, parent):
        seen.add(u)
        for v in g[u]:
            if v == parent:
                continue
            if v in seen or dfs(v, u):
                return True
        return False

    return any(s not in seen and dfs(s, -1) for s in range(n))


def has_cycle_directed(n, edge_list):
    g = defaultdict(list)
    for u, v in edge_list:
        g[u].append(v)
    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * n

    def dfs(u):
        color[u] = GRAY
        for v in g[u]:
            if color[v] == GRAY:
                return True
            if color[v] == WHITE and dfs(v):
                return True
        color[u] = BLACK
        return False

    return any(color[s] == WHITE and dfs(s) for s in range(n))


print("undirected triangle:", has_cycle_undirected(3, [(0, 1), (1, 2), (2, 0)]),
      "| undirected path:", has_cycle_undirected(3, [(0, 1), (1, 2)]))
print("directed 0->1->2->0:", has_cycle_directed(3, [(0, 1), (1, 2), (2, 0)]),
      "| directed diamond:", has_cycle_directed(4, [(0, 1), (0, 2), (1, 3), (2, 3)]))
# Note: the directed diamond is NOT a cycle, though an undirected check would
# see one. That is why directed graphs need the colour method.

# =================================================================
# 7. TOPOLOGICAL SORT (Kahn's algorithm)
# =================================================================
# Order the nodes of a DAG so every edge u -> v has u BEFORE v
# (e.g. take prerequisite courses first).
#   1. count in-degrees
#   2. queue every node with in-degree 0 (nothing required before it)
#   3. pop a node, output it, "remove" its edges; any neighbour that drops to
#      in-degree 0 joins the queue
# If fewer than n nodes come out, the graph has a cycle.
print("\n=== 7. Topological sort ===")


def topo_sort(n, edge_list):
    g = defaultdict(list)
    indeg = [0] * n
    for u, v in edge_list:
        g[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else None


# 5 -> 0, 5 -> 2, 4 -> 0, 4 -> 1, 2 -> 3, 3 -> 1
print("topo_sort:", topo_sort(6, [(5, 0), (5, 2), (4, 0), (4, 1), (2, 3), (3, 1)]))
print("with a cycle:", topo_sort(2, [(0, 1), (1, 0)]))

# =================================================================
# 8. BIPARTITE (2-COLORING)
# =================================================================
# Can the nodes be split into two groups with every edge going BETWEEN the
# groups? BFS and give each neighbour the opposite colour; a conflict = no.
# (Equivalent: the graph has no odd-length cycle.)
print("\n=== 8. Bipartite ===")


def is_bipartite(n, edge_list):
    g = defaultdict(list)
    for u, v in edge_list:
        g[u].append(v)
        g[v].append(u)
    color = {}
    for s in range(n):
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


print("square (even cycle):", is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
      "| triangle (odd cycle):", is_bipartite(3, [(0, 1), (1, 2), (2, 0)]))

# =================================================================
# 9. DIJKSTRA
# =================================================================
# Shortest paths when edges have NON-NEGATIVE weights. BFS is not enough:
# a path with more edges can be cheaper.
# Always expand the closest unfinished node next -> a min-heap of (dist, node).
# A node can be in the heap several times; skip outdated entries.
# O((V + E) log V).
print("\n=== 9. Dijkstra ===")


def dijkstra(n, weighted_edges, src):
    g = defaultdict(list)
    for u, v, w in weighted_edges:
        g[u].append((v, w))
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                       # an old, longer entry: ignore it
        for v, w in g[u]:
            if d + w < dist[v]:            # "relax" the edge
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


#   0 --4--> 1          direct 0->1 costs 4, but 0->2->1 costs 1 + 2 = 3
#   0 --1--> 2 --2--> 1 --5--> 3,   2 --8--> 3
print("dijkstra from 0:", dijkstra(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 5), (2, 3, 8)], 0))
# With NEGATIVE weights Dijkstra can be wrong; use Bellman-Ford instead.

# =================================================================
# 10. GRIDS ARE GRAPHS
# =================================================================
# Each cell is a node; its neighbours are up/down/left/right (or 8 ways).
# You don't build an adjacency list: generate neighbours on the fly.
# (06_queues already did BFS on grids: islands, rotting oranges.)
print("\n=== 10. Grids ===")
grid = ["..#",
        ".##",
        "..."]


def grid_neighbors(r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == ".":
            yield nr, nc


print("open neighbours of (0, 0):", list(grid_neighbors(0, 0)))

# =================================================================
# 11. WHICH PATTERN?
# =================================================================
#   "connected?", "number of groups / islands / provinces" -> DFS/BFS components
#   "fewest steps / moves" (all edges cost the same)       -> BFS
#   "cheapest / shortest with weights >= 0"                -> Dijkstra
#   "order with prerequisites / dependencies"              -> topological sort
#   "is it possible to finish?" (dependencies)             -> cycle in a directed graph
#   "split into two groups", "no two neighbours same"      -> bipartite colouring
#   "redundant connection", groups that merge over time    -> union-find (03_advanced)
#   states + moves (lock, word ladder, puzzles)            -> BFS over states
print("\nDone. Now open exercises.py!")