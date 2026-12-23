# DSA in Python - Basic to Advanced

Prerequisite: the Python course in `../python_dsa_basics/`.
New here? Read `../START_HERE.md` first. It explains how to run Python on this machine.

**Before any topic, read `00_problem_solving/lesson.md`.** It teaches the
step-by-step method that every lesson and exercise in this course uses.

Every data-structure folder contains the same three files:

| File | Purpose |
|------|---------|
| `lesson.py` | Theory in comments + a from-scratch implementation + the classic patterns. Run it and read it top to bottom. |
| `exercises.py` | 12-13 problems graded WARM-UP -> CORE -> CHALLENGE, each with hints. Replace `raise NotImplementedError`, run, aim for all `[PASS]`. |
| `solutions.py` | Explained answers with time/space complexity. Runs the same tests. Look only after trying! |

`grader.py` is the shared test runner. You never need to edit it.

Run any file from inside its folder, for example:

```
cd dsa\01_basic\01_arrays
python lesson.py
python exercises.py
```

(On Windows, if `python` opens the Microsoft Store, try `py` instead, or see
"Make the python command work" in `../START_HERE.md`. On macOS/Linux use `python3`.
You can also just click the Run button in VS Code.)

## Roadmap (all topics ready - do them in this order)

### Step 0 - `00_problem_solving/lesson.md`
The 7-step method, a fully worked example, and what to do when you are stuck.

### Level 1 - Basic (`01_basic/`)
| # | Folder | Key ideas | Problems |
|---|--------|-----------|----------|
| 1 | `01_arrays` | Dynamic arrays, two pointers, sliding window, prefix sums, Kadane | 13 |
| 2 | `02_strings` | Immutability, frequency arrays, palindromes, anagrams, rolling hash, parsing | 12 |
| 3 | `03_hash_tables` | Building a hash map, counting, complement lookup, grouping, prefix sum + map | 12 |
| 4 | `04_linked_lists` | Dummy head, reversal, fast/slow pointers, merging, doubly linked list | 12 |
| 5 | `05_stacks` | Bracket matching, expression evaluation, monotonic stack, min stack | 12 |
| 6 | `06_queues` | Circular queue, deque, BFS on grids, multi-source BFS, monotonic deque | 12 |

### Level 2 - Intermediate (`02_intermediate/`)
| # | Folder | Key ideas | Problems |
|---|--------|-----------|----------|
| 1 | `01_binary_trees` | Traversals, "ask the children" recursion, diameter, path sums, LCA, serialize | 12 |
| 2 | `02_binary_search_trees` | Insert/search/delete, validation, k-th smallest, iterator, recover swapped nodes | 12 |
| 3 | `03_heaps` | Heap from scratch, top-k, merge k lists, two heaps (median), scheduling | 12 |
| 4 | `04_graphs` | BFS/DFS, components, cycles, topological sort, bipartite, Dijkstra, bridges | 12 |
| 5 | `05_tries` | Prefix trees, autocomplete, wildcard search, word search II, bitwise trie | 12 |

### Level 3 - Advanced (`03_advanced/`)
| # | Folder | Key ideas | Problems |
|---|--------|-----------|----------|
| 1 | `01_union_find` | Path compression, union by size, Kruskal MST, weighted union-find | 12 |
| 2 | `02_segment_trees` | Range queries + point updates, lazy propagation, counting over values | 12 |
| 3 | `03_fenwick_trees` | Binary Indexed Tree, inversions, range add, k-th element, 2D BIT | 12 |
| 4 | `04_lru_cache` | Hash map + doubly linked list, LFU, O(1) randomized sets, design questions | 12 |
| 5 | `05_sparse_tables` | O(1) range min/max/gcd, binary lifting, LCA, huge jumps | 12 |

## How to study each topic

1. Run `lesson.py` and read every comment. Re-type the implementation yourself once.
2. Do `exercises.py` in order. WARM-UP builds the basics, CORE covers the standard
   interview patterns, and CHALLENGE combines them.
3. Spend at least 20 minutes on a problem before reading a hint. Read one hint at a time.
4. Read `solutions.py` and compare: complexity, edge cases, cleaner tricks.
5. Re-solve the ones you missed a few days later, and note them in a `my_notes.md` mistake log.