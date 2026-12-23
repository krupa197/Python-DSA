"""
EXERCISES - Practice what you learned
=====================================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution, then run the file.
The test runner shows PASS / FAIL / TODO for every exercise.
Stuck? Re-read the lesson in brackets, then check solutions.py.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------
# 1. [Lesson 01/02] Sum of the digits of a non-negative integer.
#    sum_of_digits(98765) -> 35       (use % and //, no str())
# ---------------------------------------------------------------
def sum_of_digits(n):
    raise NotImplementedError


# ---------------------------------------------------------------
# 2. [Lesson 02] FizzBuzz: return a list of strings for 1..n.
#    Multiples of 3 -> "Fizz", of 5 -> "Buzz", of both -> "FizzBuzz",
#    otherwise the number as a string.
#    fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
# ---------------------------------------------------------------
def fizzbuzz(n):
    raise NotImplementedError


# ---------------------------------------------------------------
# 3. [Lesson 02/09] Largest number in a list WITHOUT using max().
#    Return None for an empty list.
#    find_max([3, 9, 2]) -> 9
# ---------------------------------------------------------------
def find_max(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 4. [Lesson 03] Compute x ** n recursively in O(log n).  n >= 0.
#    fast_power(2, 10) -> 1024
# ---------------------------------------------------------------
def fast_power(x, n):
    raise NotImplementedError


# ---------------------------------------------------------------
# 5. [Lesson 04] Palindrome check using TWO POINTERS.
#    Ignore case and every character that is not a letter or digit.
#    is_palindrome("A man, a plan, a canal: Panama") -> True
# ---------------------------------------------------------------
def is_palindrome(s):
    raise NotImplementedError


# ---------------------------------------------------------------
# 6. [Lesson 04] Move all zeros to the end IN PLACE, keeping the order
#    of the other elements. Return the same list.
#    move_zeros([0, 1, 0, 3, 12]) -> [1, 3, 12, 0, 0]
# ---------------------------------------------------------------
def move_zeros(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 7. [Lesson 05] Two Sum in O(n): return the indexes [i, j] of the two
#    numbers that add up to target (exactly one answer exists).
#    two_sum([2, 7, 11, 15], 9) -> [0, 1]
# ---------------------------------------------------------------
def two_sum(nums, target):
    raise NotImplementedError


# ---------------------------------------------------------------
# 8. [Lesson 05] Index of the first character that appears exactly once,
#    or -1 if there is none.
#    first_unique_char("leetcode") -> 0,  first_unique_char("aabb") -> -1
# ---------------------------------------------------------------
def first_unique_char(s):
    raise NotImplementedError


# ---------------------------------------------------------------
# 9. [Lesson 05/06] Are a and b anagrams (same letters, same counts)?
#    is_anagram("listen", "silent") -> True
# ---------------------------------------------------------------
def is_anagram(a, b):
    raise NotImplementedError


# ---------------------------------------------------------------
# 10. [Lesson 06] Valid brackets using a STACK.
#     is_valid_brackets("({[]})") -> True,  is_valid_brackets("(]") -> False
# ---------------------------------------------------------------
def is_valid_brackets(s):
    raise NotImplementedError


# ---------------------------------------------------------------
# 11. [Lesson 06] Iterative binary search on a sorted list.
#     Return the index of target, or -1.  Do NOT use bisect or .index().
#     binary_search([1, 3, 5, 7], 5) -> 2
# ---------------------------------------------------------------
def binary_search(arr, target):
    raise NotImplementedError


# ---------------------------------------------------------------
# 12. [Lesson 07] Reverse a singly linked list and return the new head.
#     1 -> 2 -> 3 -> None   becomes   3 -> 2 -> 1 -> None
# ---------------------------------------------------------------
def reverse_linked_list(head):
    raise NotImplementedError


# ===============================================================
# TEST RUNNER - you don't need to change anything below
# ===============================================================
def _from_list(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def _to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# name -> list of (description, call, expected)
TESTS = {
    "sum_of_digits": [
        ("98765", lambda f: f(98765), 35),
        ("0", lambda f: f(0), 0),
        ("1000", lambda f: f(1000), 1),
    ],
    "fizzbuzz": [
        ("5", lambda f: f(5), ["1", "2", "Fizz", "4", "Buzz"]),
        ("15 (last)", lambda f: f(15)[-1], "FizzBuzz"),
        ("0", lambda f: f(0), []),
    ],
    "find_max": [
        ("[3, 9, 2]", lambda f: f([3, 9, 2]), 9),
        ("[-5, -2, -9]", lambda f: f([-5, -2, -9]), -2),
        ("[]", lambda f: f([]), None),
    ],
    "fast_power": [
        ("2, 10", lambda f: f(2, 10), 1024),
        ("3, 0", lambda f: f(3, 0), 1),
        ("5, 3", lambda f: f(5, 3), 125),
        ("2, 1000", lambda f: f(2, 1000), 2 ** 1000),
    ],
    "is_palindrome": [
        ("'A man, a plan...'", lambda f: f("A man, a plan, a canal: Panama"), True),
        ("'race a car'", lambda f: f("race a car"), False),
        ("''", lambda f: f(""), True),
    ],
    "move_zeros": [
        ("[0,1,0,3,12]", lambda f: f([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0]),
        ("[0]", lambda f: f([0]), [0]),
        ("[1,2]", lambda f: f([1, 2]), [1, 2]),
    ],
    "two_sum": [
        ("[2,7,11,15], 9", lambda f: sorted(f([2, 7, 11, 15], 9)), [0, 1]),
        ("[3,2,4], 6", lambda f: sorted(f([3, 2, 4], 6)), [1, 2]),
        ("[3,3], 6", lambda f: sorted(f([3, 3], 6)), [0, 1]),
    ],
    "first_unique_char": [
        ("'leetcode'", lambda f: f("leetcode"), 0),
        ("'loveleetcode'", lambda f: f("loveleetcode"), 2),
        ("'aabb'", lambda f: f("aabb"), -1),
    ],
    "is_anagram": [
        ("listen/silent", lambda f: f("listen", "silent"), True),
        ("rat/car", lambda f: f("rat", "car"), False),
        ("aab/abb", lambda f: f("aab", "abb"), False),
    ],
    "is_valid_brackets": [
        ("'({[]})'", lambda f: f("({[]})"), True),
        ("'(]'", lambda f: f("(]"), False),
        ("'(('", lambda f: f("(("), False),
        ("')'", lambda f: f(")"), False),
    ],
    "binary_search": [
        ("[1,3,5,7], 5", lambda f: f([1, 3, 5, 7], 5), 2),
        ("[1,3,5,7], 4", lambda f: f([1, 3, 5, 7], 4), -1),
        ("[], 1", lambda f: f([], 1), -1),
        ("[1,3,5,7], 7", lambda f: f([1, 3, 5, 7], 7), 3),
    ],
    "reverse_linked_list": [
        ("1->2->3", lambda f: _to_list(f(_from_list([1, 2, 3]))), [3, 2, 1]),
        ("5", lambda f: _to_list(f(_from_list([5]))), [5]),
    ],
}


def run_tests(namespace):
    passed_ex = todo_ex = 0
    for i, (name, cases) in enumerate(TESTS.items(), 1):
        fn = namespace[name]
        failures = []
        todo = False
        for desc, call, expected in cases:
            try:
                got = call(fn)
            except NotImplementedError:
                todo = True
                break
            except Exception as e:  # show the error instead of crashing
                failures.append(f"{name}({desc}) raised {type(e).__name__}: {e}")
                continue
            if got != expected:
                failures.append(f"{name}({desc}) returned {got!r}, expected {expected!r}")
        if todo:
            todo_ex += 1
            print(f"[TODO] {i:>2}. {name}")
        elif failures:
            print(f"[FAIL] {i:>2}. {name}")
            for msg in failures:
                print("         ", msg)
        else:
            passed_ex += 1
            print(f"[PASS] {i:>2}. {name}")
    print(f"\n{passed_ex}/{len(TESTS)} exercises passed, {todo_ex} still TODO.")


if __name__ == "__main__":
    run_tests(globals())