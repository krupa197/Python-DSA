"""
STRINGS - SOLUTIONS (look only after trying exercises.py!)
==========================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import Counter, defaultdict

from exercises import TESTS          # same tests as the exercises
from grader import run_tests         # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Reverse - O(n). Strings are immutable, so swap inside a list.
def reverse_string(s):
    chars = list(s)
    i, j = 0, len(chars) - 1
    while i < j:
        chars[i], chars[j] = chars[j], chars[i]
        i, j = i + 1, j - 1
    return "".join(chars)


# 2. Count vowels - O(n). Lower-case ONCE, not on every character.
def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")


# 3. Anagram with a 26-slot array - O(n) time, O(1) space.
#    +1 for a, -1 for b: every slot is 0 exactly when the counts match.
def is_anagram(a, b):
    if len(a) != len(b):
        return False
    counts = [0] * 26
    for x, y in zip(a, b):
        counts[ord(x) - ord("a")] += 1
        counts[ord(y) - ord("a")] -= 1
    return all(c == 0 for c in counts)


# ---------------- CORE ----------------

# 4. Compression - O(n). Collect pieces in a list, join once.
#    Edge cases: empty string, and results that are not shorter ("aa" -> "a2").
def compress(s):
    if not s:
        return s
    parts, count = [], 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            count += 1
        else:
            parts.append(s[i - 1] + str(count))
            count = 1
    out = "".join(parts)
    return out if len(out) < len(s) else s


# 5. Longest common prefix - O(total characters).
#    Scan the shortest word column by column; stop at the first mismatch.
def longest_common_prefix(words):
    if not words:
        return ""
    shortest = min(words, key=len)
    for i, ch in enumerate(shortest):
        for w in words:
            if w[i] != ch:
                return shortest[:i]
    return shortest


# 6. Group anagrams - O(n * k log k). Anagrams share the key sorted(word).
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())


# 7. Longest unique substring - O(n). Remember the last index of each char.
#    The check last_seen[ch] >= left ignores copies that already left the
#    window (that is the "abba" case).
def longest_unique_substring(s):
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


# 8. Almost palindrome - O(n).
#    Move inward while the ends match. At the first mismatch, one of the two
#    characters must be deleted: try both, each as a plain palindrome check.
def almost_palindrome(s):
    def is_pal(i, j):
        while i < j:
            if s[i] != s[j]:
                return False
            i, j = i + 1, j - 1
        return True

    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return is_pal(i + 1, j) or is_pal(i, j - 1)
        i, j = i + 1, j - 1
    return True


# ---------------- CHALLENGE ----------------

# 9. Longest palindromic substring - O(n^2) time, O(1) space.
#    Expand from each center: a character (odd length) and a gap (even length).
def longest_palindrome(s):
    best_start, best_len = 0, 0
    for c in range(len(s)):
        for left, right in ((c, c), (c, c + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            if right - left - 1 > best_len:
                best_start, best_len = left + 1, right - left - 1
    return s[best_start:best_start + best_len]


# 10. Character replacement - O(n).
#     A window needs (length - most common count) replacements.
#     max_count never needs to go DOWN: a window can only beat the best answer
#     if its most common letter appears more often than any seen before.
def character_replacement(s, k):
    counts = defaultdict(int)
    left = max_count = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        max_count = max(max_count, counts[ch])
        while (right - left + 1) - max_count > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# 11. Decode string - O(length of output). A stack remembers the outer level.
#     '['  -> push (text so far, repeat count), start a fresh level
#     ']'  -> pop, outer text + current * count
def decode_string(s):
    stack = []
    current, num = "", 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)          # numbers can have several digits
        elif ch == "[":
            stack.append((current, num))
            current, num = "", 0
        elif ch == "]":
            prev, count = stack.pop()
            current = prev + current * count
        else:
            current += ch
    return current


# 12. Minimum window substring - O(len(s) + len(t)).
#     'missing' = how many characters of t the window still lacks, so checking
#     "does the window contain all of t?" is just missing == 0.
def min_window(s, t):
    need = Counter(t)
    missing = len(t)
    left = 0
    best = (float("inf"), 0, 0)               # (length, start, end)
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1                         # may go negative = extra copies
        while missing == 0:                   # valid: try to shrink
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right + 1)
            need[s[left]] += 1
            if need[s[left]] > 0:             # we just removed a needed char
                missing += 1
            left += 1
    return "" if best[0] == float("inf") else s[best[1]:best[2]]


if __name__ == "__main__":
    run_tests(TESTS, globals())