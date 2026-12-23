"""
LINKED LISTS - EXERCISES
========================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
TIP: for every problem, DRAW the boxes and arrows on paper before coding.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


# =================================================================
# WARM-UP
# =================================================================

# 1. Number of nodes in the list.
#    list_length(1 -> 2 -> 3) -> 3       list_length(None) -> 0
#    Hint 1: walk with `while cur:` and count.
def list_length(head):
    raise NotImplementedError


# 2. Value at position k (0-based), or -1 if the list is too short.
#    get_kth(10 -> 20 -> 30, 1) -> 20
#    Hint 1: step k times, but stop if you fall off the end.
def get_kth(head, k):
    raise NotImplementedError


# 3. Delete EVERY node whose value is val. Return the new head.
#    delete_value(7 -> 1 -> 7 -> 2, 7) -> 1 -> 2
#    Hint 1: the head itself may need deleting (several times!).
#    Hint 2: a dummy node in front of head removes that special case.
def delete_value(head, val):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Reverse the list. Return the new head.
#    reverse_list(1 -> 2 -> 3) -> 3 -> 2 -> 1
#    Target: O(n) time, O(1) space.
#    Hint 1: three variables: prev, cur, nxt.
#    Hint 2: save cur.next BEFORE you overwrite it.
def reverse_list(head):
    raise NotImplementedError


# 5. Return the MIDDLE node. With two middles, return the second one.
#    middle_node(1..5) -> node 3        middle_node(1..6) -> node 4
#    Target: one pass.
#    Hint 1: slow moves 1 step, fast moves 2 steps.
def middle_node(head):
    raise NotImplementedError


# 6. Merge two SORTED lists into one sorted list by relinking nodes.
#    merge_two(1 -> 2 -> 4, 1 -> 3 -> 4) -> 1 -> 1 -> 2 -> 3 -> 4 -> 4
#    Target: O(n + m) time, O(1) extra space.
#    Hint 1: dummy node + a tail pointer.
#    Hint 2: when one list runs out, attach the other one in a single step.
def merge_two(a, b):
    raise NotImplementedError


# 7. Remove the n-th node from the END (n is valid). Return the new head.
#    remove_nth_from_end(1..5, 2) -> 1 -> 2 -> 3 -> 5
#    Target: one pass.
#    Hint 1: move a lead pointer n steps ahead first.
#    Hint 2: start both pointers at a dummy node, so removing the head works.
def remove_nth_from_end(head, n):
    raise NotImplementedError


# 8. Does the list contain a cycle?
#    Target: O(1) extra space (no set of visited nodes).
#    Hint 1: a fast runner on a circular track always catches the slow one.
#    Hint 2: compare nodes with `is`, not values.
def has_cycle(head):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Is the list a palindrome?
#    is_palindrome_list(1 -> 2 -> 2 -> 1) -> True
#    Target: O(n) time, O(1) extra space (copying into a Python list is O(n)
#    space - do it first if stuck, then improve).
#    Hint 1: find the middle, reverse the second half.
#    Hint 2: walk both halves together and compare.
def is_palindrome_list(head):
    raise NotImplementedError


# 10. Reorder IN PLACE: L0 -> Ln -> L1 -> Ln-1 -> L2 -> ...  (return nothing)
#     1 -> 2 -> 3 -> 4 -> 5  becomes  1 -> 5 -> 2 -> 4 -> 3
#     Hint 1: it combines three patterns you already know.
#     Hint 2: middle (fast/slow), reverse the second half, then weave the
#             two halves together. Cut the first half's end (set .next = None)!
def reorder_list(head):
    raise NotImplementedError


# 11. Add two numbers stored as lists of digits in REVERSE order.
#     (2 -> 4 -> 3) + (5 -> 6 -> 4) = 7 -> 0 -> 8      (342 + 465 = 807)
#     Hint 1: add digit by digit like on paper, keeping a carry.
#     Hint 2: keep looping while a OR b OR carry is non-zero.
def add_two_numbers(a, b):
    raise NotImplementedError


# 12. Reverse the nodes in groups of k. A final group shorter than k stays as is.
#     reverse_k_group(1..5, 2) -> 2 -> 1 -> 4 -> 3 -> 5
#     reverse_k_group(1..5, 3) -> 3 -> 2 -> 1 -> 4 -> 5
#     Target: O(n) time, O(1) extra space.
#     Hint 1: before reversing a group, check that k nodes are left.
#     Hint 2: keep `group_prev` = the node just before the group. After
#             reversing, connect group_prev to the new group head, and the old
#             group head (now the group's tail) to the next group.
def reverse_k_group(head, k):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def build(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head, limit=1000):
    out = []
    while head and len(out) < limit:      # limit protects against accidental cycles
        out.append(head.val)
        head = head.next
    return out


def with_cycle(values, pos):
    """Build a list whose last node points back to the node at index pos."""
    head = build(values)
    if pos < 0:
        return head
    nodes, cur = [], head
    while cur:
        nodes.append(cur)
        cur = cur.next
    nodes[-1].next = nodes[pos]
    return head


def _reorder(f, values):
    head = build(values)
    f(head)
    return to_list(head)


TESTS = {
    "list_length": [
        ("1->2->3", lambda f: f(build([1, 2, 3])), 3),
        ("empty", lambda f: f(None), 0),
    ],
    "get_kth": [
        ("10->20->30, 1", lambda f: f(build([10, 20, 30]), 1), 20),
        ("10->20->30, 0", lambda f: f(build([10, 20, 30]), 0), 10),
        ("10->20->30, 3", lambda f: f(build([10, 20, 30]), 3), -1),
        ("empty, 0", lambda f: f(None, 0), -1),
    ],
    "delete_value": [
        ("7->1->7->2, 7", lambda f: to_list(f(build([7, 1, 7, 2]), 7)), [1, 2]),
        ("7->7->7, 7", lambda f: to_list(f(build([7, 7, 7]), 7)), []),
        ("1->2, 9", lambda f: to_list(f(build([1, 2]), 9)), [1, 2]),
    ],
    "reverse_list": [
        ("1->2->3", lambda f: to_list(f(build([1, 2, 3]))), [3, 2, 1]),
        ("single", lambda f: to_list(f(build([1]))), [1]),
        ("empty", lambda f: to_list(f(None)), []),
    ],
    "middle_node": [
        ("1..5", lambda f: to_list(f(build([1, 2, 3, 4, 5]))), [3, 4, 5]),
        ("1..6", lambda f: to_list(f(build([1, 2, 3, 4, 5, 6]))), [4, 5, 6]),
        ("single", lambda f: to_list(f(build([9]))), [9]),
    ],
    "merge_two": [
        ("124 + 134", lambda f: to_list(f(build([1, 2, 4]), build([1, 3, 4]))), [1, 1, 2, 3, 4, 4]),
        ("empty + 0", lambda f: to_list(f(None, build([0]))), [0]),
        ("empty + empty", lambda f: to_list(f(None, None)), []),
    ],
    "remove_nth_from_end": [
        ("1..5, 2", lambda f: to_list(f(build([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5]),
        ("[1], 1", lambda f: to_list(f(build([1]), 1)), []),
        ("[1,2], 2 (head)", lambda f: to_list(f(build([1, 2]), 2)), [2]),
    ],
    "has_cycle": [
        ("3->2->0->-4 -> back to 2", lambda f: f(with_cycle([3, 2, 0, -4], 1)), True),
        ("1->2 -> back to 1", lambda f: f(with_cycle([1, 2], 0)), True),
        ("no cycle", lambda f: f(build([1, 2, 3])), False),
        ("empty", lambda f: f(None), False),
    ],
    "is_palindrome_list": [
        ("1->2->2->1", lambda f: f(build([1, 2, 2, 1])), True),
        ("1->2->3->2->1", lambda f: f(build([1, 2, 3, 2, 1])), True),
        ("1->2", lambda f: f(build([1, 2])), False),
        ("single", lambda f: f(build([1])), True),
    ],
    "reorder_list": [
        ("1..4", lambda f: _reorder(f, [1, 2, 3, 4]), [1, 4, 2, 3]),
        ("1..5", lambda f: _reorder(f, [1, 2, 3, 4, 5]), [1, 5, 2, 4, 3]),
        ("single", lambda f: _reorder(f, [1]), [1]),
    ],
    "add_two_numbers": [
        ("342 + 465", lambda f: to_list(f(build([2, 4, 3]), build([5, 6, 4]))), [7, 0, 8]),
        ("0 + 0", lambda f: to_list(f(build([0]), build([0]))), [0]),
        ("9999999 + 9999", lambda f: to_list(f(build([9] * 7), build([9] * 4))),
         [8, 9, 9, 9, 0, 0, 0, 1]),
    ],
    "reverse_k_group": [
        ("1..5, 2", lambda f: to_list(f(build([1, 2, 3, 4, 5]), 2)), [2, 1, 4, 3, 5]),
        ("1..5, 3", lambda f: to_list(f(build([1, 2, 3, 4, 5]), 3)), [3, 2, 1, 4, 5]),
        ("1..4, 1", lambda f: to_list(f(build([1, 2, 3, 4]), 1)), [1, 2, 3, 4]),
        ("1..6, 3", lambda f: to_list(f(build([1, 2, 3, 4, 5, 6]), 3)), [3, 2, 1, 6, 5, 4]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())