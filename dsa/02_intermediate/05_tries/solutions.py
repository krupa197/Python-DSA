"""
TRIES - SOLUTIONS (look only after trying exercises.py!)
========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import deque

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


class Node:
    def __init__(self):
        self.children = {}            # char -> Node
        self.is_end = False
        self.count = 0                # words passing through (problem 3)
        self.score = 0                # sum of values below (problem 8)
        self.suggestions = []         # up to 3 words (problem 6)
        self.word = None              # the word ending here (problems 7, 9)


def _build(words):
    root = Node()
    for w in words:
        node = root
        for ch in w:
            node = node.children.setdefault(ch, Node())
            node.count += 1
        node.is_end = True
        node.word = w
    return root


# ---------------- WARM-UP ----------------

# 1. Trie - O(L) per operation. search and starts_with share the walk;
#    only the final check differs (is_end or not).
class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, Node())
        node.is_end = True

    def _walk(self, s):
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


# 2. Longest common prefix - O(total characters).
#    The common prefix ends where the trie branches or where a word ends.
def longest_common_prefix(words):
    if not words:
        return ""
    node = _build(words)
    out = []
    while len(node.children) == 1 and not node.is_end:
        ch, node = next(iter(node.children.items()))
        out.append(ch)
    return "".join(out)


# 3. Count with prefix - O(total characters) to build, O(L) to query.
#    Each node counts the words passing through it.
def count_with_prefix(words, prefix):
    root = _build(words)
    node = root
    for ch in prefix:
        node = node.children.get(ch)
        if node is None:
            return 0
    return len(words) if node is root else node.count


# ---------------- CORE ----------------

# 4. Wildcard dictionary - add O(L); search O(L) without dots, and in the
#    worst case every branch is explored with dots.
class WordDictionary:
    def __init__(self):
        self.root = Node()

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, Node())
        node.is_end = True

    def search(self, pattern):
        def dfs(node, i):
            if i == len(pattern):
                return node.is_end
            if pattern[i] == ".":
                return any(dfs(child, i + 1) for child in node.children.values())
            child = node.children.get(pattern[i])
            return child is not None and dfs(child, i + 1)

        return dfs(self.root, 0)


# 5. Replace words - O(total characters). Stop at the FIRST root that ends,
#    which is the shortest one.
def replace_words(roots, sentence):
    root = _build(roots)
    out = []
    for word in sentence.split():
        node, replacement = root, word
        for i, ch in enumerate(word):
            node = node.children.get(ch)
            if node is None:
                break
            if node.is_end:
                replacement = word[:i + 1]
                break
        out.append(replacement)
    return " ".join(out)


# 6. Search suggestions - insert products in sorted order, so the first 3
#    words passing through each node are its 3 alphabetical suggestions.
def suggested_products(products, search_word):
    root = Node()
    for p in sorted(products):
        node = root
        for ch in p:
            node = node.children.setdefault(ch, Node())
            if len(node.suggestions) < 3:
                node.suggestions.append(p)
    out, node = [], root
    for ch in search_word:
        node = node.children.get(ch) if node else None
        out.append(node.suggestions[:] if node else [])
    return out


# 7. Longest buildable word - DFS that only enters nodes where a word ends,
#    so every prefix on the path is itself a word. Children in alphabetical
#    order + "strictly longer" keeps the alphabetically smallest on ties.
def longest_word(words):
    root = _build(words)
    best = ""

    def dfs(node):
        nonlocal best
        for ch in sorted(node.children):
            child = node.children[ch]
            if child.is_end:
                if len(child.word) > len(best):
                    best = child.word
                dfs(child)

    dfs(root)
    return best


# 8. Map sum - O(L) per operation. Each node stores the total value of all
#    keys below it. Overwriting a key adds only the difference.
class MapSum:
    def __init__(self):
        self.root = Node()
        self.values = {}

    def insert(self, key, val):
        delta = val - self.values.get(key, 0)
        self.values[key] = val
        node = self.root
        for ch in key:
            node = node.children.setdefault(ch, Node())
            node.score += delta

    def sum(self, prefix):
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return 0
        return node.score


# ---------------- CHALLENGE ----------------

# 9. Word search II - walk the board and the trie together. A path stops as
#    soon as no word has that prefix (the big saving over one search per word).
def find_words(board, words):
    root = _build(words)
    rows, cols = len(board), len(board[0])
    found = set()

    def dfs(r, c, node):
        ch = board[r][c]
        nxt = node.children.get(ch)
        if nxt is None:
            return
        if nxt.is_end:
            found.add(nxt.word)
        board[r][c] = "#"                     # used on the current path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, nxt)
        board[r][c] = ch                      # backtrack

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return sorted(found)


# 10. Maximum XOR - O(n * 32). A trie of bits, highest bit first. For each
#     number, choose the OPPOSITE bit whenever possible: a 1 in a high bit
#     is worth more than all the lower bits together.
def find_maximum_xor(nums):
    BITS = 31
    root = {}
    for x in nums:
        node = root
        for b in range(BITS, -1, -1):
            node = node.setdefault((x >> b) & 1, {})
    best = 0
    for x in nums:
        node, cur = root, 0
        for b in range(BITS, -1, -1):
            bit = (x >> b) & 1
            if 1 - bit in node:
                cur |= 1 << b
                node = node[1 - bit]
            else:
                node = node[bit]
        best = max(best, cur)
    return best


# 11. Stream checker - words stored REVERSED, so checking "does a word end at
#     the newest letter?" becomes a prefix walk from the newest letter back.
#     O(max word length) per query.
class StreamChecker:
    def __init__(self, words):
        self.root = _build(w[::-1] for w in words)
        self.recent = deque(maxlen=max(len(w) for w in words))

    def query(self, letter):
        self.recent.appendleft(letter)        # newest letter first
        node = self.root
        for ch in self.recent:
            node = node.children.get(ch)
            if node is None:
                return False
            if node.is_end:
                return True
        return False


# 12. Concatenated words - process words from shortest to longest; a word is
#     tested against a trie containing only SHORTER words, so any successful
#     split uses at least two pieces.
#     can[i] = "word[:i] splits into known words". From each reachable i,
#     walk the trie forward and mark every j where a known word ends.
#     O(sum of L^2).
def concatenated_words(words):
    root = Node()
    result = []
    for w in sorted(words, key=len):
        if not w:
            continue
        n = len(w)
        can = [False] * (n + 1)
        can[0] = True
        for i in range(n):
            if not can[i]:
                continue
            node = root
            for j in range(i, n):
                node = node.children.get(w[j])
                if node is None:
                    break
                if node.is_end:
                    can[j + 1] = True
        if can[n]:
            result.append(w)
        node = root                           # now add w for longer words
        for ch in w:
            node = node.children.setdefault(ch, Node())
        node.is_end = True
    return sorted(result)


if __name__ == "__main__":
    run_tests(TESTS, globals())