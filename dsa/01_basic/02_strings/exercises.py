"""
STRINGS - EXERCISES
===================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md on every problem.

Levels:  WARM-UP (use the basics)  ->  CORE (standard patterns)  ->  CHALLENGE
Hints:   read ONE hint, try again, and only then read the next.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


# =================================================================
# WARM-UP
# =================================================================

# 1. Reverse a string WITHOUT slicing ([::-1]) or reversed().
#    reverse_string("hello") -> "olleh"
#    Target: O(n).
#    Hint 1: strings are immutable, so convert to a list first.
#    Hint 2: two pointers swap the ends, then "".join(list).
def reverse_string(s):
    raise NotImplementedError


# 2. Count the vowels (a, e, i, o, u), ignoring case.
#    count_vowels("Hello World") -> 3
#    Hint 1: s.lower() once, then loop.
#    Hint 2: checking `ch in "aeiou"` is fine (it is a 5-character string).
def count_vowels(s):
    raise NotImplementedError


# 3. Are a and b anagrams? (same letters, same counts; lowercase a-z only)
#    is_anagram("anagram", "nagaram") -> True
#    Target: O(n). Try it WITHOUT Counter, using a 26-slot list.
#    Hint 1: different lengths -> False immediately.
#    Hint 2: +1 for each letter of a, -1 for each letter of b, all slots must end at 0.
def is_anagram(a, b):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Run-length compression. Return the compressed string only if it is
#    STRICTLY shorter than the original, otherwise return the original.
#    compress("aabcccccaaa") -> "a2b1c5a3"      compress("abc") -> "abc"
#    Hint 1: walk the string, count how long the current run is.
#    Hint 2: append pieces to a list and "".join at the end (not +=).
def compress(s):
    raise NotImplementedError


# 5. Longest common prefix of a list of words ("" if none or the list is empty).
#    longest_common_prefix(["flower", "flow", "flight"]) -> "fl"
#    Hint 1: the answer can't be longer than the shortest word.
#    Hint 2: compare column by column: character i of every word.
def longest_common_prefix(words):
    raise NotImplementedError


# 6. Group anagrams together. Return a list of groups (any order).
#    group_anagrams(["eat","tea","tan","ate","nat","bat"])
#        -> [["eat","tea","ate"], ["tan","nat"], ["bat"]]
#    Target: O(n * k) or O(n * k log k), k = word length.
#    Hint 1: all anagrams should map to the SAME key in a dict.
#    Hint 2: "".join(sorted(word)) is a key; so is a tuple of 26 counts.
def group_anagrams(words):
    raise NotImplementedError


# 7. Length of the longest substring with no repeating characters.
#    longest_unique_substring("abcabcbb") -> 3
#    Target: O(n). (Fully worked in 00_problem_solving - try without looking!)
#    Hint 1: variable sliding window.
#    Hint 2: test "abba": an old index outside the window must be ignored.
def longest_unique_substring(s):
    raise NotImplementedError


# 8. Can s become a palindrome by deleting AT MOST one character?
#    almost_palindrome("abca") -> True (delete 'b' or 'c')   almost_palindrome("abc") -> False
#    Target: O(n).
#    Hint 1: two pointers. While the ends match, move inward.
#    Hint 2: at the first mismatch you have exactly two choices: skip the left
#            character or skip the right one. Check whether either remainder is a palindrome.
def almost_palindrome(s):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Longest palindromic SUBSTRING.
#    longest_palindrome("forgeeksskeegfor") -> "geeksskeeg"
#    Target: O(n^2) time, O(1) space.
#    Hint 1: brute force is O(n^3). What does every palindrome have in its middle?
#    Hint 2: expand around each of the 2n-1 centers (a character, or a gap).
def longest_palindrome(s):
    raise NotImplementedError


# 10. Longest substring you can make all ONE letter by replacing at most k
#     characters (uppercase A-Z).
#     character_replacement("AABABBA", 1) -> 4   ("AABA" -> "AAAA")
#     Target: O(n).
#     Hint 1: a window is fixable if (window length - count of its most common letter) <= k.
#     Hint 2: sliding window with a count dict; shrink while the window is not fixable.
def character_replacement(s, k):
    raise NotImplementedError


# 11. Decode "k[encoded]" strings, which may be nested.
#     decode_string("3[a2[c]]") -> "accaccacc"
#     Hint 1: when you see '[', you must "pause" the current string and count.
#     Hint 2: use a stack of (string_so_far, repeat_count). On ']', pop and
#             combine: previous + current * count. Numbers can have several digits.
def decode_string(s):
    raise NotImplementedError


# 12. Minimum window substring: the shortest substring of s containing every
#     character of t (with multiplicity). Return "" if none exists.
#     min_window("ADOBECODEBANC", "ABC") -> "BANC"
#     Target: O(len(s) + len(t)).
#     Hint 1: expand 'right' until the window contains everything, then shrink
#             'left' as far as possible while it still does; record the best.
#     Hint 2: keep a count of how many characters are still MISSING, so the
#             "does it contain everything?" check is O(1).
def min_window(s, t):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def _norm_groups(groups):
    return sorted(sorted(g) for g in groups)


TESTS = {
    "reverse_string": [
        ("'hello'", lambda f: f("hello"), "olleh"),
        ("'ab'", lambda f: f("ab"), "ba"),
        ("''", lambda f: f(""), ""),
    ],
    "count_vowels": [
        ("'Hello World'", lambda f: f("Hello World"), 3),
        ("'xyz'", lambda f: f("xyz"), 0),
        ("'AEIOUaeiou'", lambda f: f("AEIOUaeiou"), 10),
    ],
    "is_anagram": [
        ("anagram/nagaram", lambda f: f("anagram", "nagaram"), True),
        ("rat/car", lambda f: f("rat", "car"), False),
        ("a/ab", lambda f: f("a", "ab"), False),
        ("aab/abb", lambda f: f("aab", "abb"), False),
    ],
    "compress": [
        ("'aabcccccaaa'", lambda f: f("aabcccccaaa"), "a2b1c5a3"),
        ("'abc'", lambda f: f("abc"), "abc"),
        ("'aa' (not shorter)", lambda f: f("aa"), "aa"),
        ("'aaa'", lambda f: f("aaa"), "a3"),
        ("''", lambda f: f(""), ""),
    ],
    "longest_common_prefix": [
        ("flower/flow/flight", lambda f: f(["flower", "flow", "flight"]), "fl"),
        ("dog/racecar/car", lambda f: f(["dog", "racecar", "car"]), ""),
        ("[]", lambda f: f([]), ""),
        ("one word", lambda f: f(["alone"]), "alone"),
        ("ab/a", lambda f: f(["ab", "a"]), "a"),
    ],
    "group_anagrams": [
        ("eat/tea/tan/ate/nat/bat",
         lambda f: _norm_groups(f(["eat", "tea", "tan", "ate", "nat", "bat"])),
         [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
        ("['']", lambda f: _norm_groups(f([""])), [[""]]),
    ],
    "longest_unique_substring": [
        ("'abcabcbb'", lambda f: f("abcabcbb"), 3),
        ("'bbbbb'", lambda f: f("bbbbb"), 1),
        ("'pwwkew'", lambda f: f("pwwkew"), 3),
        ("'abba'", lambda f: f("abba"), 2),
        ("''", lambda f: f(""), 0),
    ],
    "almost_palindrome": [
        ("'aba'", lambda f: f("aba"), True),
        ("'abca'", lambda f: f("abca"), True),
        ("'abc'", lambda f: f("abc"), False),
        ("'deeee'", lambda f: f("deeee"), True),
        ("'ebcbbececabbacecbbcbe'", lambda f: f("ebcbbececabbacecbbcbe"), True),
    ],
    "longest_palindrome": [
        ("'forgeeksskeegfor'", lambda f: f("forgeeksskeegfor"), "geeksskeeg"),
        ("'cbbd'", lambda f: f("cbbd"), "bb"),
        ("'a'", lambda f: f("a"), "a"),
        ("'xabacd'", lambda f: f("xabacd"), "aba"),
    ],
    "character_replacement": [
        ("'ABAB', 2", lambda f: f("ABAB", 2), 4),
        ("'AABABBA', 1", lambda f: f("AABABBA", 1), 4),
        ("'ABCDE', 0", lambda f: f("ABCDE", 0), 1),
    ],
    "decode_string": [
        ("'3[a]2[bc]'", lambda f: f("3[a]2[bc]"), "aaabcbc"),
        ("'3[a2[c]]'", lambda f: f("3[a2[c]]"), "accaccacc"),
        ("'2[abc]3[cd]ef'", lambda f: f("2[abc]3[cd]ef"), "abcabccdcdcdef"),
        ("'10[a]'", lambda f: f("10[a]"), "a" * 10),
    ],
    "min_window": [
        ("ADOBECODEBANC / ABC", lambda f: f("ADOBECODEBANC", "ABC"), "BANC"),
        ("a / a", lambda f: f("a", "a"), "a"),
        ("a / aa", lambda f: f("a", "aa"), ""),
        ("aaflslflsldkalskaaa / aaa", lambda f: f("aaflslflsldkalskaaa", "aaa"), "aaa"),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())