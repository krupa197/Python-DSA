"""
GRAPHS - SOLUTIONS (look only after trying exercises.py!)
=========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
import heapq
from collections import defaultdict, deque

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path

DIRS4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def _undirected(edges):
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    return g


# ---------------- WARM-UP ----------------

# 1. Components - O(V + E). Each traversal from an unseen node = one component.
def count_components(n, edges):
    g = _undirected(edges)
    seen = set()
    count = 0
    for s in range(n):
        if s in seen:
            continue
        count += 1
        seen.add(s)
        stack = [s]
        while stack:
            u = stack.pop()
            for v in g[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return count


# 2. Valid path - O(V + E). BFS from source, stop at destination.
def valid_path(n, edges, source, destination):
    g = _undirected(edges)
    seen = {source}
    q = deque([source])
    while q:
        u = q.popleft()
        if u == destination:
            return True
        for v in g[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return False


# 3. Town judge - O(n + E). Only degrees matter:
#    trusting someone costs 1 point, being trusted earns 1 point.
def find_judge(n, trust):
    score = [0] * (n + 1)
    for a, b in trust:
        score[a] -= 1
        score[b] += 1
    for person in range(1, n + 1):
        if score[person] == n - 1:
            return person
    return -1


# ---------------- CORE ----------------

def _topo(n, prerequisites):
    """Kahn's algorithm. Edge b -> a for "take b before a"."""
    g = defaultdict(list)
    indeg = [0] * n
    for a, b in prerequisites:
        g[b].append(a)
        indeg[a] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order


# 4. Course schedule - O(V + E). Finishable <=> no cycle <=> Kahn outputs all n.
def can_finish(num_courses, prerequisites):
    return len(_topo(num_courses, prerequisites)) == num_courses


# 5. Course order - O(V + E). The topological order itself (or [] on a cycle).
def course_order(num_courses, prerequisites):
    order = _topo(num_courses, prerequisites)
    return order if len(order) == num_courses else []


# 6. Bipartite - O(V + E). BFS colouring from every uncoloured node.
def is_bipartite(graph):
    color = {}
    for s in range(len(graph)):
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


# 7. Max island area - O(rows * cols). DFS counts each island's cells once.
def max_area_island(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or (r, c) in seen:
                continue
            seen.add((r, c))
            stack, area = [(r, c)], 0
            while stack:
                cr, cc = stack.pop()
                area += 1
                for dr, dc in DIRS4:
                    nr, nc = cr + dr, cc + dc
                    if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1
                            and (nr, nc) not in seen):
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            best = max(best, area)
    return best


# 8. Network delay - Dijkstra, O((V + E) log V).
#    Everyone has the signal when the SLOWEST node gets it.
def network_delay_time(times, n, k):
    g = defaultdict(list)
    for u, v, w in times:
        g[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in dist:                      # already finalized with a smaller d
            continue
        dist[u] = d
        for v, w in g[u]:
            if v not in dist:
                heapq.heappush(heap, (d + w, v))
    return max(dist.values()) if len(dist) == n else -1


# ---------------- CHALLENGE ----------------

# 9. Word ladder - BFS over words. O(N * L * 26) neighbour checks.
#    Removing a word from the set when it is queued = marking it visited.
def word_ladder(begin, end, word_list):
    words = set(word_list)
    if end not in words:
        return 0
    q = deque([(begin, 1)])
    words.discard(begin)
    while q:
        word, steps = q.popleft()
        if word == end:
            return steps
        for i in range(len(word)):
            for ch in "abcdefghijklmnopqrstuvwxyz":
                nxt = word[:i] + ch + word[i + 1:]
                if nxt in words:
                    words.remove(nxt)
                    q.append((nxt, steps + 1))
    return 0


# 10. Pacific-Atlantic - O(rows * cols).
#     Reverse the flow: start from each ocean's border and climb UPHILL.
#     A cell reached from both oceans can drain into both.
def pacific_atlantic(heights):
    rows, cols = len(heights), len(heights[0])

    def reach(starts):
        seen = set(starts)
        q = deque(starts)
        while q:
            r, c = q.popleft()
            for dr, dc in DIRS4:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen
                        and heights[nr][nc] >= heights[r][c]):
                    seen.add((nr, nc))
                    q.append((nr, nc))
        return seen

    pacific = reach([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    atlantic = reach([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return [[r, c] for r, c in sorted(pacific & atlantic)]


# 11. Cheapest flight with <= k stops - Bellman-Ford limited to k + 1 rounds,
#     O(k * E). Round i finds the cheapest price using at most i flights.
#     Reading from 'prev' (last round's prices) stops a round from chaining
#     two flights together.
def find_cheapest_price(n, flights, src, dst, k):
    INF = float("inf")
    price = [INF] * n
    price[src] = 0
    for _ in range(k + 1):
        prev = price[:]
        for u, v, w in flights:
            if prev[u] + w < price[v]:
                price[v] = prev[u] + w
    return price[dst] if price[dst] != INF else -1


# 12. Bridges (Tarjan) - O(V + E).
#     time[u] = when DFS first reached u.
#     low[u]  = the earliest time reachable from u's subtree, using tree edges
#               downward plus at most one back edge.
#     The tree edge u - v is a bridge if low[v] > time[u]: nothing below v can
#     climb back to u or above without using that edge.
def critical_connections(n, connections):
    g = _undirected(connections)
    time = [-1] * n
    low = [0] * n
    bridges = []
    clock = 0

    def dfs(u, parent):
        nonlocal clock
        time[u] = low[u] = clock
        clock += 1
        for v in g[u]:
            if v == parent:
                continue
            if time[v] == -1:              # tree edge
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > time[u]:
                    bridges.append([u, v])
            else:                          # back edge
                low[u] = min(low[u], time[v])

    for s in range(n):
        if time[s] == -1:
            dfs(s, -1)
    return bridges


if __name__ == "__main__":
    run_tests(TESTS, globals())