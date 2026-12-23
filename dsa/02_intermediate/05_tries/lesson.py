"""
DSA LEVEL 2 - TOPIC 5: TRIES (PREFIX TREES)
===========================================
Run:  python lesson.py

Prerequisite: 03_hash_tables, 01_binary_trees.

Contents
  1. What a trie is
  2. A trie from scratch: insert, search, starts_with
  3. Counting words with a prefix
  4. Collecting all words with a prefix (autocomplete)
  5. Deleting a word
  6. Pattern: wildcard search with DFS ('.' matches any letter)
  7. Pattern: replace words by their shortest root
  8. Pattern: trie + grid DFS (word search)
  9. Bitwise trie (maximum XOR) - a preview of advanced tricks
 10. How to recognize which pattern to use
"""

# =================================================================
# 1. WHAT A TRIE IS
# =================================================================
# A tree where each EDGE is a character. A path from the root spells a
# prefix. A flag on a node says "a word ends here".
#
#   words: car, cat, cart, dog
#
#            (root)
#            /    \
#           c      d
#           |      |
#           a      o
#          / \     |
#        r*   t*   g*        * = end of a word
#        |
#        t*
#
# Shared prefixes are stored ONCE. Looking up a word of length L costs
# O(L), no matter how many words are stored. A hash set also finds whole
# words in O(L), but it can't answer "which words start with 'ca'?"
# without scanning everything. That prefix question is what tries are for.


# =================================================================
# 2. A TRIE FROM SCRATCH
# =================================================================
class TrieNode:
    def __init__(self):
        self.children = {}        # char -> TrieNode
        self.is_end = False       # does a word end at this node?
        self.prefix_count = 0     # how many words pass through this node


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):                    # O(L)
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
            node.prefix_count += 1
        node.is_end = True

    def _walk(self, prefix):                   # O(L): node at the end of prefix
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):                    # whole word?
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):             # any word with this prefix?
        return self._walk(prefix) is not None

    def count_prefix(self, prefix):            # how many words have it?
        node = self._walk(prefix)
        return node.prefix_count if node else 0

    def words_with_prefix(self, prefix):       # autocomplete
        node = self._walk(prefix)
        out = []

        def dfs(n, path):
            if n.is_end:
                out.append(prefix + "".join(path))
            for ch in sorted(n.children):      # sorted -> alphabetical results
                path.append(ch)
                dfs(n.children[ch], path)
                path.pop()

        if node:
            dfs(node, [])
        return out

    def delete(self, word):
        """Remove a word if present; prune nodes nobody uses anymore."""
        if not self.search(word):
            return False
        node = self.root
        for ch in word:
            child = node.children[ch]
            child.prefix_count -= 1
            if child.prefix_count == 0:        # no other word uses this branch
                del node.children[ch]
                return True
            node = child
        node.is_end = False
        return True


print("=== 2-4. Trie basics ===")
t = Trie()
for w in ["car", "cat", "cart", "care", "dog", "do"]:
    t.insert(w)
print("search('car'):", t.search("car"), "| search('ca'):", t.search("ca"))
print("starts_with('ca'):", t.starts_with("ca"), "| starts_with('x'):", t.starts_with("x"))
print("count_prefix('car'):", t.count_prefix("car"), "(car, cart, care)")
print("words_with_prefix('ca'):", t.words_with_prefix("ca"))
print("words_with_prefix('do'):", t.words_with_prefix("do"))

print("\n=== 5. Delete ===")
t.delete("cart")
print("after delete('cart'):", t.words_with_prefix("ca"), "| search('car'):", t.search("car"))
t.delete("do")
print("after delete('do'):", t.words_with_prefix("d"), "| 'dog' still there:", t.search("dog"))


# =================================================================
# 6. WILDCARD SEARCH
# =================================================================
# '.' matches any letter. At a '.', try EVERY child: a DFS over the trie.
def wildcard_search(trie, pattern):
    def dfs(node, i):
        if i == len(pattern):
            return node.is_end
        ch = pattern[i]
        if ch == ".":
            return any(dfs(child, i + 1) for child in node.children.values())
        child = node.children.get(ch)
        return child is not None and dfs(child, i + 1)

    return dfs(trie.root, 0)


print("\n=== 6. Wildcard ===")
for p in ["c.r", "..g", "ca.e", "c..t"]:
    print(f"  wildcard_search({p!r}) = {wildcard_search(t, p)}")


# =================================================================
# 7. SHORTEST ROOT REPLACEMENT
# =================================================================
# Walk each word down the trie of roots; stop at the FIRST end-of-word.
def replace_words(roots, sentence):
    rt = Trie()
    for r in roots:
        rt.insert(r)
    out = []
    for word in sentence.split():
        node, prefix = rt.root, []
        for ch in word:
            if ch not in node.children or node.is_end:
                break
            node = node.children[ch]
            prefix.append(ch)
        out.append("".join(prefix) if node.is_end else word)
    return " ".join(out)


print("\n=== 7. Replace words ===")
print(replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery"))


# =================================================================
# 8. TRIE + GRID DFS (word search)
# =================================================================
# Find every dictionary word that can be traced in a letter grid by moving
# up/down/left/right without reusing a cell. Checking each word separately
# repeats work; walking the grid and the trie TOGETHER stops a path as soon
# as no word has that prefix.
def find_words(board, words):
    root = TrieNode()
    for w in words:
        node = root
        for ch in w:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True
        node.word = w
    rows, cols = len(board), len(board[0])
    found = set()

    def dfs(r, c, node):
        ch = board[r][c]
        nxt = node.children.get(ch)
        if nxt is None:
            return                              # no word continues this way: prune
        if nxt.is_end:
            found.add(nxt.word)
        board[r][c] = "#"                       # mark as used on this path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, nxt)
        board[r][c] = ch                        # undo (backtrack)

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return sorted(found)


print("\n=== 8. Word search ===")
board = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
print("find_words:", find_words(board, ["oath", "pea", "eat", "rain"]))


# =================================================================
# 9. BITWISE TRIE: MAXIMUM XOR OF TWO NUMBERS
# =================================================================
# Store numbers by their bits, highest bit first (each node has children
# 0 and 1). For each number, walk the trie and prefer the OPPOSITE bit at
# every level: a 1 in a high bit beats anything in the lower bits.
def max_xor(nums, bits=31):
    root = {}
    for x in nums:
        node = root
        for b in range(bits, -1, -1):
            node = node.setdefault((x >> b) & 1, {})
    best = 0
    for x in nums:
        node, cur = root, 0
        for b in range(bits, -1, -1):
            bit = (x >> b) & 1
            if 1 - bit in node:                 # the opposite bit exists: take it
                cur |= 1 << b
                node = node[1 - bit]
            else:
                node = node[bit]
        best = max(best, cur)
    return best


print("\n=== 9. Max XOR ===")
print("max_xor([3, 10, 5, 25, 2, 8]) =", max_xor([3, 10, 5, 25, 2, 8]), "(5 ^ 25)")

# =================================================================
# 10. WHICH PATTERN?
# =================================================================
#   "starts with", "prefix", "autocomplete"     -> trie (+ DFS to list words)
#   "how many words share a prefix"             -> trie with counts per node
#   "search with '.' wildcards"                 -> trie + DFS branching on '.'
#   "shortest root / dictionary prefix"         -> walk the trie, stop at first end
#   "find many words in a grid"                 -> trie + backtracking DFS
#   "maximum XOR pair"                          -> bitwise trie
#   only exact lookups, no prefixes             -> a plain set is simpler
print("\nDone. Now open exercises.py!")