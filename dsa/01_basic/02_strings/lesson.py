"""
DSA LEVEL 1 - TOPIC 2: STRINGS
==============================
Run:  python lesson.py

Prerequisite: 01_arrays (a string is an array of characters).

Contents
  1. How strings work (immutable arrays of characters)
  2. Building strings efficiently
  3. Characters as numbers (ord / chr) and frequency arrays
  4. Pattern: two pointers (palindromes, reversing words)
  5. Pattern: expand around center (longest palindrome)
  6. Pattern: counting / anagrams (Counter, 26-slot arrays, signatures)
  7. Pattern: sliding window on strings
  8. String matching: naive search vs rolling hash
  9. Parsing: walking a string with an index
 10. How to recognize which pattern to use
"""
from collections import Counter

# =================================================================
# 1. HOW STRINGS WORK
# =================================================================
# A Python string is an array of characters, so s[i] is O(1) and len(s) is O(1).
# BUT strings are IMMUTABLE: you can never change one in place.
# Every "change" (s + "x", s.replace, s.upper, s[1:]) builds a NEW string, O(n).
print("=== 1. Immutability ===")
s = "hello"
t = s.upper()
print("s =", s, "| s.upper() =", t, "(s itself did not change)")
try:
    s[0] = "J"
except TypeError as e:
    print("s[0] = 'J' ->", type(e).__name__)

# To edit characters, convert to a list (mutable), edit, then join back.
chars = list(s)
chars[0] = "J"
print("edited via list:", "".join(chars))

# =================================================================
# 2. BUILDING STRINGS EFFICIENTLY
# =================================================================
# result += piece inside a loop may copy the whole result each time -> O(n^2).
# Collect pieces in a list and join ONCE at the end -> O(n).
print("\n=== 2. Building strings ===")


def compress(s):
    """Run-length encoding: 'aaabcc' -> 'a3b1c2'."""
    if not s:
        return ""
    parts = []
    count = 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            count += 1
        else:                          # the run ended (or we reached the end)
            parts.append(s[i - 1] + str(count))
            count = 1
    return "".join(parts)


print("compress('aaabcc') =", compress("aaabcc"))

# =================================================================
# 3. CHARACTERS AS NUMBERS
# =================================================================
# ord(c) gives the character code, chr(n) gives it back.
# For lowercase letters, ord(c) - ord('a') maps 'a'..'z' to 0..25.
# A list of 26 counters is a fast, fixed-size "frequency array".
print("\n=== 3. ord / chr and frequency arrays ===")
print("ord('a') =", ord("a"), "| ord('z') =", ord("z"), "| chr(99) =", chr(99))


def letter_counts(word):
    counts = [0] * 26
    for ch in word:
        counts[ord(ch) - ord("a")] += 1
    return counts


c = letter_counts("banana")
print("banana -> a:", c[0], "b:", c[1], "n:", c[ord("n") - ord("a")])


# Caesar cipher: shift each letter by k, wrapping around with % 26
def caesar(word, k):
    return "".join(chr((ord(ch) - ord("a") + k) % 26 + ord("a")) for ch in word)


print("caesar('xyz', 3) =", caesar("xyz", 3))

# =================================================================
# 4. TWO POINTERS ON STRINGS
# =================================================================
print("\n=== 4. Two pointers ===")


def is_palindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return False
        i, j = i + 1, j - 1
    return True


print("racecar:", is_palindrome("racecar"), "| hello:", is_palindrome("hello"))


# Reverse the words, not the letters
def reverse_words(sentence):
    words = sentence.split()          # split() with no argument drops extra spaces
    i, j = 0, len(words) - 1
    while i < j:
        words[i], words[j] = words[j], words[i]
        i, j = i + 1, j - 1
    return " ".join(words)


print("reverse_words('  the sky  is blue ') =", repr(reverse_words("  the sky  is blue ")))

# =================================================================
# 5. EXPAND AROUND CENTER
# =================================================================
# Every palindrome has a center: one character ("aba") or a gap ("abba").
# There are 2n - 1 centers. Expand outward from each while the ends match.
# O(n^2) time, O(1) space, much better than checking all O(n^2) substrings
# at O(n) each (which would be O(n^3)).
print("\n=== 5. Expand around center ===")


def longest_palindrome(s):
    best_start, best_len = 0, 0
    for center in range(len(s)):
        for left, right in ((center, center), (center, center + 1)):  # odd, even
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # the loop overshot by one on each side
            length = right - left - 1
            if length > best_len:
                best_start, best_len = left + 1, length
    return s[best_start:best_start + best_len]


print("longest_palindrome('babad') =", longest_palindrome("babad"))
print("longest_palindrome('cbbd')  =", longest_palindrome("cbbd"))

# =================================================================
# 6. COUNTING AND ANAGRAMS
# =================================================================
# Two strings are anagrams if they have the same character counts.
# Three ways, from simplest to fastest:
#   sorted(a) == sorted(b)          O(n log n)
#   Counter(a) == Counter(b)        O(n)
#   26-slot arrays compared         O(n), no hashing at all
print("\n=== 6. Anagrams ===")
print("sorted  :", sorted("listen") == sorted("silent"))
print("Counter :", Counter("listen") == Counter("silent"))
print("array   :", letter_counts("listen") == letter_counts("silent"))

# A SIGNATURE groups anagrams together: all anagrams share one key.
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for w in words:
    key = tuple(letter_counts(w))     # a tuple is hashable, a list is not
    groups.setdefault(key, []).append(w)
print("groups:", list(groups.values()))

# =================================================================
# 7. SLIDING WINDOW ON STRINGS
# =================================================================
# Same idea as for arrays. The "state" of the window is usually a set or a
# Counter of the characters inside it.
print("\n=== 7. Sliding window ===")


def longest_unique_substring(s):
    """See dsa/00_problem_solving/lesson.md for the full walkthrough."""
    last_seen = {}                    # char -> last index where it appeared
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1  # jump past the earlier copy
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


print("longest_unique_substring('abcabcbb') =", longest_unique_substring("abcabcbb"))


# Fixed-size window: find every anagram of p inside s
def find_anagrams(s, p):
    k = len(p)
    if k > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:k])
    result = [0] if window == need else []
    for i in range(k, len(s)):
        window[s[i]] += 1             # character entering
        old = s[i - k]                # character leaving
        window[old] -= 1
        if window[old] == 0:
            del window[old]           # keep the Counter comparable to 'need'
        if window == need:
            result.append(i - k + 1)
    return result


print("find_anagrams('cbaebabacd', 'abc') =", find_anagrams("cbaebabacd", "abc"))

# =================================================================
# 8. STRING MATCHING
# =================================================================
# "Where does pattern p occur in text t?"
# Naive: try every start position, compare up to len(p) chars -> O(n * m).
# Rolling hash (Rabin-Karp): turn each window into a number, and update the
# number in O(1) when the window slides. Compare characters only when the
# numbers match -> O(n + m) on average.
print("\n=== 8. String matching ===")


def naive_find_all(text, pat):
    out = []
    for i in range(len(text) - len(pat) + 1):
        if text[i:i + len(pat)] == pat:
            out.append(i)
    return out


def rabin_karp(text, pat):
    n, m = len(text), len(pat)
    if m == 0 or m > n:
        return []
    BASE, MOD = 256, 1_000_000_007
    high = pow(BASE, m - 1, MOD)          # weight of the leftmost character
    h_pat = h_win = 0
    for i in range(m):
        h_pat = (h_pat * BASE + ord(pat[i])) % MOD
        h_win = (h_win * BASE + ord(text[i])) % MOD
    out = []
    for i in range(n - m + 1):
        if h_win == h_pat and text[i:i + m] == pat:   # double-check on a match
            out.append(i)
        if i + m < n:                                 # slide: drop left, add right
            h_win = (h_win - ord(text[i]) * high) % MOD
            h_win = (h_win * BASE + ord(text[i + m])) % MOD
    return out


print("naive     :", naive_find_all("abracadabra", "abra"))
print("rabin_karp:", rabin_karp("abracadabra", "abra"))
# In real code, text.find(pat) and 'pat in text' are fast and fine to use.

# =================================================================
# 9. PARSING WITH AN INDEX
# =================================================================
# Many problems give a string to interpret. Walk it with an index i and
# read one "token" (a number, a word) at a time.
print("\n=== 9. Parsing ===")


def sum_numbers_in(s):
    """'a12b3c45' -> 12 + 3 + 45 = 60"""
    total = i = 0
    while i < len(s):
        if s[i].isdigit():
            num = 0
            while i < len(s) and s[i].isdigit():   # read the whole number
                num = num * 10 + (ord(s[i]) - ord("0"))
                i += 1
            total += num
        else:
            i += 1
    return total


print("sum_numbers_in('a12b3c45') =", sum_numbers_in("a12b3c45"))

# =================================================================
# 10. WHICH PATTERN?
# =================================================================
#   "palindrome", "reverse"                   -> two pointers
#   "longest palindromic substring"           -> expand around center
#   "anagram", "same letters", "permutation"  -> counting (Counter / 26 array)
#   "group words that are similar"            -> signature as dict key
#   "longest/shortest substring such that"    -> variable sliding window
#   "every substring of length k"             -> fixed sliding window
#   "find pattern in text"                    -> find / rolling hash
#   "evaluate / decode / parse"               -> index walk (often with a stack)
print("\nDone. Now open exercises.py!")