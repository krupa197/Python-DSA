"""
GRAPHS - EXERCISES
==================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
For every graph problem, answer these 4 questions BEFORE coding:
    1. What are the NODES?            (numbers, cells, words, states ...)
    2. What are the EDGES?            (given list, grid neighbours, one-letter changes ...)
    3. Directed or undirected? Weighted?
    4. Which tool?   BFS (fewest steps) | DFS (explore / components)
                     topological sort (order) | Dijkstra (weights >= 0)

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import heapq  # noqa: F401  (you will want these)
import os
import sys
from collections import defaultdict, deque  # noqa: F401

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Number of connected components in an undirected graph with nodes 0..n-1.
#    count_components(5, [[0, 1], [1, 2], [3, 4]]) -> 2
#    Hint 1: build an adjacency list first.
#    Hint 2: every DFS/BFS started from an unseen node finds one new component.
def count_components(n, edges):
    raise NotImplementedError


# 2. Is there a path from source to destination (undirected)?
#    valid_path(3, [[0, 1], [1, 2], [2, 0]], 0, 2) -> True
#    Hint 1: BFS or DFS from source; stop as soon as you reach destination.
def valid_path(n, edges, source, destination):
    raise NotImplementedError


# 3. Town judge. People 1..n; trust[i] = [a, b] means a trusts b.
#    The judge trusts nobody, and everybody else trusts the judge.
#    Return the judge's label, or -1.
#    find_judge(3, [[1, 3], [2, 3]]) -> 3
#    Hint 1: this is about DEGREES - no traversal needed.
#    Hint 2: score = in-degree - out-degree; the judge has score n - 1.
def find_judge(n, trust):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Course schedule. prerequisites[i] = [a, b] means "take b before a".
#    Can you finish all courses?
#    can_finish(2, [[1, 0], [0, 1]]) -> False
#    Hint 1: it is impossible exactly when the directed graph has a cycle.
#    Hint 2: Kahn's algorithm: if fewer than n courses come out, there's a cycle.
def can_finish(num_courses, prerequisites):
    raise NotImplementedError


# 5. Return ANY valid order to take all courses, or [] if impossible.
#    course_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) -> e.g. [0, 1, 2, 3]
#    Hint 1: topological sort. Edge direction: b -> a.
def course_order(num_courses, prerequisites):
    raise NotImplementedError


# 6. Is the graph bipartite? graph[i] = list of neighbours of node i
#    (undirected, maybe disconnected).
#    is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) -> True
#    Hint 1: give neighbours opposite colours with BFS.
#    Hint 2: start a new BFS from every uncoloured node (disconnected parts!).
def is_bipartite(graph):
    raise NotImplementedError


# 7. Area of the largest island in a grid of 0/1 ints (4-directional).
#    max_area_island([[1,1,0],[1,0,0],[0,0,1]]) -> 3
#    Hint 1: a DFS from a land cell counts the cells it visits.
#    Hint 2: mark cells as visited so they are not counted twice.
def max_area_island(grid):
    raise NotImplementedError


# 8. Network delay. times[i] = [u, v, w]: a signal goes u -> v in w time.
#    Nodes are 1..n; send from k. How long until ALL nodes have it? -1 if never.
#    network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) -> 2
#    Hint 1: shortest time to every node, with weights: Dijkstra.
#    Hint 2: the answer is the LARGEST of those shortest times.
def network_delay_time(times, n, k):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Word ladder: number of WORDS in the shortest transformation sequence
#    from begin to end, changing one letter at a time, every intermediate
#    word in word_list. 0 if impossible.
#    word_ladder("hit", "cog", ["hot","dot","dog","lot","log","cog"]) -> 5
#    Hint 1: words are nodes; an edge joins words that differ in one letter.
#    Hint 2: BFS from begin. Generate neighbours by trying all 26 letters at
#            each position and checking a SET of allowed words.
def word_ladder(begin, end, word_list):
    raise NotImplementedError


# 10. Pacific-Atlantic water flow. Water flows to a neighbour with height
#     <= current. The Pacific touches the top and left edges, the Atlantic the
#     bottom and right edges. Return every [r, c] that can reach BOTH (any order).
#     Hint 1: searching from every cell is slow. Reverse the question.
#     Hint 2: BFS/DFS from each ocean's edge cells, moving UPHILL (>=). Return
#             the cells reached by both searches.
def pacific_atlantic(heights):
    raise NotImplementedError


# 11. Cheapest flight from src to dst with at most k STOPS (k + 1 flights).
#     flights[i] = [u, v, price]. -1 if impossible.
#     find_cheapest_price(3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 1) -> 200
#     Hint 1: plain Dijkstra ignores the stop limit and can be wrong here.
#     Hint 2: Bellman-Ford limited to k + 1 rounds: each round relaxes every
#             flight once, using a COPY of the previous round's prices.
def find_cheapest_price(n, flights, src, dst, k):
    raise NotImplementedError


# 12. Critical connections (bridges): edges whose removal disconnects the
#     graph. Undirected, nodes 0..n-1. Return them in any order.
#     critical_connections(4, [[0, 1], [1, 2], [2, 0], [1, 3]]) -> [[1, 3]]
#     Target: O(V + E)  (removing each edge and re-checking is O(E * (V + E))).
#     Hint 1: give each node a DFS discovery time, and low[u] = the earliest
#             time reachable from u's subtree using at most one back edge.
#     Hint 2: tree edge u -> v is a bridge if low[v] > time[u]
#             (v's subtree cannot climb back to u or above without that edge).
def critical_connections(n, connections):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _order_ok(f, n, prereqs):
    order = f(n, prereqs)
    if sorted(order) != list(range(n)):
        return False
    pos = {c: i for i, c in enumerate(order)}
    return all(pos[b] < pos[a] for a, b in prereqs)


def _norm_edges(edges):
    return sorted(sorted(e) for e in edges)


PA_HEIGHTS = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
FLIGHTS = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
LADDER = ["hot", "dot", "dog", "lot", "log", "cog"]

TESTS = {
    "count_components": [
        ("two groups", lambda f: f(5, [[0, 1], [1, 2], [3, 4]]), 2),
        ("one chain", lambda f: f(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1),
        ("no edges", lambda f: f(3, []), 3),
    ],
    "valid_path": [
        ("triangle", lambda f: f(3, [[0, 1], [1, 2], [2, 0]], 0, 2), True),
        ("separate parts", lambda f: f(6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5), False),
        ("source == destination", lambda f: f(1, [], 0, 0), True),
    ],
    "find_judge": [
        ("n=2", lambda f: f(2, [[1, 2]]), 2),
        ("n=3", lambda f: f(3, [[1, 3], [2, 3]]), 3),
        ("judge trusts someone", lambda f: f(3, [[1, 3], [2, 3], [3, 1]]), -1),
        ("alone", lambda f: f(1, []), 1),
    ],
    "can_finish": [
        ("[[1,0]]", lambda f: f(2, [[1, 0]]), True),
        ("cycle", lambda f: f(2, [[1, 0], [0, 1]]), False),
        ("chain", lambda f: f(3, [[1, 0], [2, 1]]), True),
        ("longer cycle", lambda f: f(3, [[1, 0], [2, 1], [0, 2]]), False),
    ],
    "course_order": [
        ("diamond is valid", lambda f: _order_ok(f, 4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True),
        ("no prerequisites is valid", lambda f: _order_ok(f, 3, []), True),
        ("cycle -> []", lambda f: f(2, [[0, 1], [1, 0]]), []),
    ],
    "is_bipartite": [
        ("square", lambda f: f([[1, 3], [0, 2], [1, 3], [0, 2]]), True),
        ("has a triangle", lambda f: f([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]), False),
        ("disconnected", lambda f: f([[], [2], [1]]), True),
    ],
    "max_area_island": [
        ("two islands", lambda f: f([[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 1, 1], [0, 0, 0, 1, 1]]), 5),
        ("small", lambda f: f([[1, 1, 0], [1, 0, 0], [0, 0, 1]]), 3),
        ("all water", lambda f: f([[0, 0]]), 0),
    ],
    "network_delay_time": [
        ("example", lambda f: f([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2),
        ("one edge", lambda f: f([[1, 2, 1]], 2, 1), 1),
        ("unreachable", lambda f: f([[1, 2, 1]], 2, 2), -1),
        ("longer path is cheaper", lambda f: f([[1, 2, 10], [1, 3, 1], [3, 2, 1]], 3, 1), 2),
    ],
    "word_ladder": [
        ("hit -> cog", lambda f: f("hit", "cog", LADDER), 5),
        ("cog missing", lambda f: f("hit", "cog", LADDER[:-1]), 0),
        ("a -> c", lambda f: f("a", "c", ["a", "b", "c"]), 2),
    ],
    "pacific_atlantic": [
        ("example", lambda f: sorted(map(list, f(PA_HEIGHTS))),
         [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]),
        ("single cell", lambda f: sorted(map(list, f([[1]]))), [[0, 0]]),
    ],
    "find_cheapest_price": [
        ("example, k=1", lambda f: f(4, FLIGHTS, 0, 3, 1), 700),
        ("k=1 uses the stop", lambda f: f(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200),
        ("k=0 must fly direct", lambda f: f(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500),
        ("unreachable", lambda f: f(3, [[0, 1, 100]], 0, 2, 1), -1),
    ],
    "critical_connections": [
        ("example", lambda f: _norm_edges(f(4, [[0, 1], [1, 2], [2, 0], [1, 3]])), [[1, 3]]),
        ("single edge", lambda f: _norm_edges(f(2, [[0, 1]])), [[0, 1]]),
        ("two triangles + bridge",
         lambda f: _norm_edges(f(6, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 5], [5, 3]])), [[2, 3]]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())