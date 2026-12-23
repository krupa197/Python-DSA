"""
TRIES - EXERCISES
=================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
On every problem ask: "is this about PREFIXES (or suffixes) of many words?"
If yes, a trie lets all those words share their common beginnings.

Node idea:   children = {}  (char -> node),  is_end = False,  plus any extra
             info the problem needs (a count, a word, a list of suggestions).

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Build a trie: insert(word), search(word) -> bool (whole word),
#    starts_with(prefix) -> bool.
#    Target: O(L) per operation, L = length of the word.
#    Hint 1: a node = a dict of children + an is_end flag.
#    Hint 2: search and starts_with share the same "walk down" loop; they
#            differ only in the final check.
class Trie:
    def __init__(self):
        pass

    def insert(self, word):
        raise NotImplementedError

    def search(self, word):
        raise NotImplementedError

    def starts_with(self, prefix):
        raise NotImplementedError


# 2. Longest common prefix, using a trie this time.
#    longest_common_prefix(["flower", "flow", "flight"]) -> "fl"
#    Hint 1: insert every word.
#    Hint 2: walk down from the root while the node has exactly ONE child and
#            no word ends there.
def longest_common_prefix(words):
    raise NotImplementedError


# 3. How many words start with the given prefix?
#    count_with_prefix(["apple", "app", "apply", "bat"], "app") -> 3
#    Hint 1: store a counter on every node: +1 for each word passing through.
#    Hint 2: the empty prefix matches every word.
def count_with_prefix(words, prefix):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Word dictionary with wildcards: add_word(word), search(pattern) where
#    '.' matches ANY one letter.
#    add bad, dad, mad -> search(".ad") True, search("b..") True, search("b.") False
#    Hint 1: normal letters follow one child; '.' must try every child.
#    Hint 2: a recursive dfs(node, index) is the cleanest way.
class WordDictionary:
    def __init__(self):
        pass

    def add_word(self, word):
        raise NotImplementedError

    def search(self, pattern):
        raise NotImplementedError


# 5. Replace every word in the sentence by its SHORTEST root from roots
#    (if it has one).
#    replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery")
#        -> "the cat was rat by the bat"
#    Hint 1: put the roots in a trie.
#    Hint 2: walk each word down; stop at the FIRST node where a root ends.
def replace_words(roots, sentence):
    raise NotImplementedError


# 6. Search suggestions. After typing each character of search_word, list up
#    to 3 products starting with the typed prefix, in alphabetical order.
#    suggested_products(["mobile","mouse","moneypot","monitor","mousepad"], "mouse")
#      -> [["mobile","moneypot","monitor"], ["mobile","moneypot","monitor"],
#          ["mouse","mousepad"], ["mouse","mousepad"], ["mouse","mousepad"]]
#    Hint 1: insert the products in SORTED order.
#    Hint 2: each node keeps a list of at most 3 words that pass through it.
#            Once the prefix leaves the trie, every later answer is [].
def suggested_products(products, search_word):
    raise NotImplementedError


# 7. Longest word that can be built ONE letter at a time from other words
#    in the list (every prefix must be a word). Ties: alphabetically smallest.
#    longest_word(["a", "banana", "app", "appl", "ap", "apply", "apple"]) -> "apple"
#    Hint 1: insert all words.
#    Hint 2: DFS from the root, only stepping into nodes where a word ENDS.
#            Visit children in alphabetical order; keep strictly longer words.
def longest_word(words):
    raise NotImplementedError


# 8. Map sum: insert(key, val) sets the value of key (overwriting an old value);
#    sum(prefix) returns the total value of all keys starting with prefix.
#    insert("apple", 3); sum("ap") -> 3; insert("app", 2); sum("ap") -> 5
#    Hint 1: store a running score on every node.
#    Hint 2: when a key is overwritten, add only the DIFFERENCE (new - old)
#            along its path. Keep the old values in a dict.
class MapSum:
    def __init__(self):
        pass

    def insert(self, key, val):
        raise NotImplementedError

    def sum(self, prefix):
        raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Word search II: every word from words that can be traced in the board
#    (up/down/left/right, no cell reused within a word). Return them SORTED.
#    Hint 1: one DFS per word repeats a lot of work. Put the words in a trie.
#    Hint 2: DFS over the board while walking down the trie at the same time;
#            stop when the trie has no child for the current letter.
def find_words(board, words):
    raise NotImplementedError


# 10. Maximum XOR of any two numbers in the list (numbers are >= 0).
#     find_maximum_xor([3, 10, 5, 25, 2, 8]) -> 28      (5 ^ 25)
#     Target: O(n * 32).
#     Hint 1: XOR is big when the HIGH bits differ.
#     Hint 2: a trie of bits (highest first). For each number, walk down and
#             take the opposite bit whenever it exists.
def find_maximum_xor(nums):
    raise NotImplementedError


# 11. Stream checker: query(letter) adds a letter to a stream and returns True
#     if some SUFFIX of the stream so far is one of the words.
#     StreamChecker(["cd", "f", "kl"]): query a,b,c,d -> F,F,F,T  (stream ends "cd")
#     Hint 1: a word must END at the newest letter, so check suffixes.
#     Hint 2: insert the words REVERSED into a trie. Walk it from the newest
#             letter backwards; keep only the last max_word_length letters.
class StreamChecker:
    def __init__(self, words):
        pass

    def query(self, letter):
        raise NotImplementedError


# 12. Concatenated words: every word in the list that is made of at least TWO
#     shorter words from the same list. Return them SORTED.
#     concatenated_words(["cat","cats","catsdogcats","dog","dogcatsdog",
#                         "hippopotamuses","rat","ratcatdogcat"])
#       -> ["catsdogcats", "dogcatsdog", "ratcatdogcat"]
#     Hint 1: a word can only be built from SHORTER words: process by length.
#     Hint 2: for each word, can[i] = "word[:i] can be split into known words".
#             From every position i with can[i], walk the trie forward and mark
#             every j where a known word ends. (This is DP - a preview!)
def concatenated_words(words):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _trie(cls):
    t = cls()
    t.insert("apple")
    out = [t.search("apple"), t.search("app"), t.starts_with("app")]
    t.insert("app")
    out += [t.search("app"), t.starts_with("b")]
    return out


def _word_dict(cls):
    d = cls()
    for w in ("bad", "dad", "mad"):
        d.add_word(w)
    return [d.search(p) for p in ("pad", "bad", ".ad", "b..", "...", "b.")]


def _map_sum(cls):
    m = cls()
    m.insert("apple", 3)
    out = [m.sum("ap")]
    m.insert("app", 2)
    out.append(m.sum("ap"))
    m.insert("apple", 2)                  # overwrite: apple is now 2
    out += [m.sum("ap"), m.sum("b")]
    return out


def _stream(cls):
    s = cls(["cd", "f", "kl"])
    return [s.query(ch) for ch in "abcdefghijkl"]


BOARD = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
PRODUCTS = ["mobile", "mouse", "moneypot", "monitor", "mousepad"]

TESTS = {
    "Trie": [
        ("insert / search / starts_with", _trie, [True, False, True, True, False]),
    ],
    "longest_common_prefix": [
        ("flower/flow/flight", lambda f: f(["flower", "flow", "flight"]), "fl"),
        ("dog/racecar/car", lambda f: f(["dog", "racecar", "car"]), ""),
        ("ab/a", lambda f: f(["ab", "a"]), "a"),
        ("one word", lambda f: f(["alone"]), "alone"),
        ("[]", lambda f: f([]), ""),
    ],
    "count_with_prefix": [
        ("'app'", lambda f: f(["apple", "app", "apply", "bat"], "app"), 3),
        ("'b'", lambda f: f(["apple", "app", "apply", "bat"], "b"), 1),
        ("'x'", lambda f: f(["apple", "app", "apply", "bat"], "x"), 0),
        ("'' matches all", lambda f: f(["apple", "app", "apply", "bat"], ""), 4),
    ],
    "WordDictionary": [
        ("bad/dad/mad", _word_dict, [False, True, True, True, True, False]),
    ],
    "replace_words": [
        ("cat/bat/rat", lambda f: f(["cat", "bat", "rat"], "the cattle was rattled by the battery"),
         "the cat was rat by the bat"),
        ("a/b/c", lambda f: f(["a", "b", "c"], "aadsfasf absbs bbab cadsfafs"), "a a b c"),
        ("shortest root wins", lambda f: f(["a", "aa", "aaa"], "aaaa"), "a"),
    ],
    "suggested_products": [
        ("mouse", lambda f: f(PRODUCTS, "mouse"),
         [["mobile", "moneypot", "monitor"], ["mobile", "moneypot", "monitor"],
          ["mouse", "mousepad"], ["mouse", "mousepad"], ["mouse", "mousepad"]]),
        ("no matches", lambda f: f(["havana"], "tatiana"), [[], [], [], [], [], [], []]),
        ("havana", lambda f: f(["havana"], "havana"), [["havana"]] * 6),
    ],
    "longest_word": [
        ("world", lambda f: f(["w", "wo", "wor", "worl", "world"]), "world"),
        ("apple beats apply", lambda f: f(["a", "banana", "app", "appl", "ap", "apply", "apple"]), "apple"),
        ("nothing buildable", lambda f: f(["bb", "ccc"]), ""),
    ],
    "MapSum": [
        ("insert / overwrite / sum", _map_sum, [3, 5, 4, 0]),
    ],
    "find_words": [
        ("example", lambda f: f([row[:] for row in BOARD], ["oath", "pea", "eat", "rain"]), ["eat", "oath"]),
        ("no reuse of cells", lambda f: f([list("ab"), list("cd")], ["abcb"]), []),
        ("single cell", lambda f: f([["a"]], ["a", "aa"]), ["a"]),
    ],
    "find_maximum_xor": [
        ("example", lambda f: f([3, 10, 5, 25, 2, 8]), 28),
        ("bigger", lambda f: f([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]), 127),
        ("[0]", lambda f: f([0]), 0),
    ],
    "StreamChecker": [
        ("cd / f / kl", _stream,
         [False, False, False, True, False, True, False, False, False, False, False, True]),
    ],
    "concatenated_words": [
        ("example", lambda f: f(["cat", "cats", "catsdogcats", "dog", "dogcatsdog",
                                 "hippopotamuses", "rat", "ratcatdogcat"]),
         ["catsdogcats", "dogcatsdog", "ratcatdogcat"]),
        ("cat/dog/catdog", lambda f: f(["cat", "dog", "catdog"]), ["catdog"]),
        ("a/aa/aaa", lambda f: f(["a", "aa", "aaa"]), ["aa", "aaa"]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())