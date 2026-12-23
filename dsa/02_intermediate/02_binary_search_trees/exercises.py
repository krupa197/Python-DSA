"""
BINARY SEARCH TREES - EXERCISES
===============================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
On every BST problem ask: "how can the ORDERING let me skip half the tree?"
and "would the INORDER (sorted) sequence make this easy?"

Trees in the examples use LeetCode level-order format: [4, 2, 7, 1, 3]
(None = missing child). The tests build the real TreeNode objects for you.

Levels:  WARM-UP -> CORE -> CHALLENGE.   Hints: read one at a time.
"""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from grader import run_tests  # noqa: E402


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


# =================================================================
# WARM-UP
# =================================================================

# 1. Return the NODE whose value is val (its whole subtree), or None.
#    search_bst([4, 2, 7, 1, 3], 2) -> the subtree [2, 1, 3]
#    Target: O(h), where h is the height.
#    Hint 1: compare val with node.val and go only ONE way.
def search_bst(root, val):
    raise NotImplementedError


# 2. Insert val (not already in the tree) and return the root.
#    insert_bst([4, 2, 7, 1, 3], 5) -> inorder becomes [1, 2, 3, 4, 5, 7]
#    Hint 1: walk down until you find an empty spot; put the new node there.
#    Hint 2: inserting into an empty tree returns the new node itself.
def insert_bst(root, val):
    raise NotImplementedError


# 3. Return (smallest value, largest value) of a non-empty BST.
#    min_max([8, 3, 10, 1, 6, None, 14]) -> (1, 14)
#    Hint 1: no full traversal needed. Which way is the smallest?
def min_max(root):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Is the tree a valid BST? (strict: duplicates are NOT allowed)
#    is_valid_bst([5, 1, 4, None, None, 3, 6]) -> False
#    is_valid_bst([5, 4, 6, None, None, 3, 7]) -> False (3 is right of 5!)
#    Hint 1: comparing each node only with its children is NOT enough.
#    Hint 2: pass an allowed (low, high) range down the tree.
def is_valid_bst(root):
    raise NotImplementedError


# 5. The k-th smallest value (k is 1-based and valid).
#    kth_smallest([5, 3, 6, 2, 4, None, None, 1], 3) -> 3
#    Target: O(h + k).
#    Hint 1: inorder visits the values in sorted order.
#    Hint 2: an iterative inorder lets you stop at the k-th visit.
def kth_smallest(root, k):
    raise NotImplementedError


# 6. Lowest common ancestor in a BST. Return its VALUE (p and q exist).
#    lca_bst([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8) -> 6
#    Target: O(h), no recursion over the whole tree.
#    Hint 1: if p and q are both smaller than the node, the LCA is on the left.
#    Hint 2: the first node where they "split" (or that equals one of them)
#            is the answer.
def lca_bst(root, p, q):
    raise NotImplementedError


# 7. Build a HEIGHT-BALANCED BST from a sorted list. Return the root.
#    sorted_array_to_bst([-10, -3, 0, 5, 9]) -> any balanced BST of these values
#    Hint 1: which element should be the root so both sides have equal size?
#    Hint 2: recurse on index ranges (lo, hi) rather than slicing.
def sorted_array_to_bst(nums):
    raise NotImplementedError


# 8. Sum of all values in [low, high] (inclusive).
#    range_sum_bst([10, 5, 15, 3, 7, None, 18], 7, 15) -> 32   (7 + 10 + 15)
#    Hint 1: if node.val < low, its whole LEFT subtree is too small: skip it.
def range_sum_bst(root, low, high):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Delete the node with value key (if present). Return the new root.
#    delete_node([5, 3, 6, 2, 4, None, 7], 3) -> inorder [2, 4, 5, 6, 7]
#    Target: O(h).
#    Hint 1: three cases: no child, one child, two children.
#    Hint 2: with two children, replace the value by the smallest value of the
#            right subtree, then delete that value from the right subtree.
def delete_node(root, key):
    raise NotImplementedError


# 10. An iterator over the BST in sorted order.
#     next() -> the next smallest value; has_next() -> bool.
#     Target: O(h) memory (do NOT store all the values), amortized O(1) per next.
#     Hint 1: it is the iterative inorder, split into pieces.
#     Hint 2: keep a stack of the "left spine"; after popping a node, push the
#             left spine of its right child.
class BSTIterator:
    def __init__(self, root):
        pass

    def next(self):
        raise NotImplementedError

    def has_next(self):
        raise NotImplementedError


# 11. Are there two DIFFERENT nodes whose values add up to k?
#     two_sum_bst([5, 3, 6, 2, 4, None, 7], 9) -> True
#     Hint 1: easiest: a set of seen values during any traversal (O(n) space).
#     Hint 2: or: inorder gives a sorted list -> two pointers from both ends.
def two_sum_bst(root, k):
    raise NotImplementedError


# 12. Exactly two nodes of a BST were SWAPPED by mistake. Fix the tree IN
#     PLACE by swapping their values back (return nothing).
#     [1, 3, None, None, 2] -> becomes [3, 1, None, None, 2]
#     Hint 1: in the inorder sequence, a swap creates one or two places
#             where a value is bigger than the next one.
#     Hint 2: the first wrong node is the bigger value at the FIRST drop; the
#             second wrong node is the smaller value at the LAST drop.
def recover_tree(root):
    raise NotImplementedError


# =================================================================
# TESTS - you don't need to change anything below
# =================================================================
def build(values):
    """LeetCode level-order list -> tree."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def to_list(root):
    """Tree -> LeetCode level-order list (trailing None removed)."""
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q.append(node.left)
        q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def inorder(root):
    return [] if root is None else inorder(root.left) + [root.val] + inorder(root.right)


def _valid(node, lo=float("-inf"), hi=float("inf")):
    if node is None:
        return True
    return lo < node.val < hi and _valid(node.left, lo, node.val) and _valid(node.right, node.val, hi)


def _balanced_height(node):
    """Height, or -1 if some node is unbalanced."""
    if node is None:
        return 0
    a, b = _balanced_height(node.left), _balanced_height(node.right)
    if a < 0 or b < 0 or abs(a - b) > 1:
        return -1
    return 1 + max(a, b)


def _sorted_check(f, nums):
    root = f(nums)
    return inorder(root) == nums, _valid(root), _balanced_height(root) >= 0


def _delete_check(f, values, key):
    root = f(build(values), key)
    return inorder(root), _valid(root)


def _iterator(cls, values):
    it = cls(build(values))
    out = [it.next(), it.next(), it.has_next(), it.next(), it.has_next(),
           it.next(), it.has_next(), it.next(), it.has_next()]
    return out


def _recover(f, values):
    root = build(values)
    f(root)
    return to_list(root)


LCA_TREE = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]

TESTS = {
    "search_bst": [
        ("[4,2,7,1,3], 2", lambda f: to_list(f(build([4, 2, 7, 1, 3]), 2)), [2, 1, 3]),
        ("[4,2,7,1,3], 5", lambda f: to_list(f(build([4, 2, 7, 1, 3]), 5)), []),
        ("[4,2,7,1,3], 7", lambda f: to_list(f(build([4, 2, 7, 1, 3]), 7)), [7]),
    ],
    "insert_bst": [
        ("[4,2,7,1,3] + 5", lambda f: inorder(f(build([4, 2, 7, 1, 3]), 5)), [1, 2, 3, 4, 5, 7]),
        ("[40,20,60] + 25", lambda f: to_list(f(build([40, 20, 60]), 25)), [40, 20, 60, None, 25]),
        ("empty + 1", lambda f: to_list(f(None, 1)), [1]),
    ],
    "min_max": [
        ("[8,3,10,1,6,None,14]", lambda f: f(build([8, 3, 10, 1, 6, None, 14])), (1, 14)),
        ("[5]", lambda f: f(build([5])), (5, 5)),
    ],
    "is_valid_bst": [
        ("[2,1,3]", lambda f: f(build([2, 1, 3])), True),
        ("[5,1,4,None,None,3,6]", lambda f: f(build([5, 1, 4, None, None, 3, 6])), False),
        ("[5,4,6,None,None,3,7]", lambda f: f(build([5, 4, 6, None, None, 3, 7])), False),
        ("[1,1] (duplicate)", lambda f: f(build([1, 1])), False),
        ("empty", lambda f: f(None), True),
    ],
    "kth_smallest": [
        ("[3,1,4,None,2], 1", lambda f: f(build([3, 1, 4, None, 2]), 1), 1),
        ("[5,3,6,2,4,None,None,1], 3", lambda f: f(build([5, 3, 6, 2, 4, None, None, 1]), 3), 3),
        ("[5,3,6,2,4,None,None,1], 6", lambda f: f(build([5, 3, 6, 2, 4, None, None, 1]), 6), 6),
    ],
    "lca_bst": [
        ("2 and 8", lambda f: f(build(LCA_TREE), 2, 8), 6),
        ("2 and 4", lambda f: f(build(LCA_TREE), 2, 4), 2),
        ("3 and 5", lambda f: f(build(LCA_TREE), 3, 5), 4),
        ("7 and 9", lambda f: f(build(LCA_TREE), 7, 9), 8),
    ],
    "sorted_array_to_bst": [
        ("[-10,-3,0,5,9]", lambda f: _sorted_check(f, [-10, -3, 0, 5, 9]), (True, True, True)),
        ("1..15", lambda f: _sorted_check(f, list(range(1, 16))), (True, True, True)),
        ("[]", lambda f: _sorted_check(f, []), (True, True, True)),
    ],
    "range_sum_bst": [
        ("[10,5,15,3,7,None,18], 7..15", lambda f: f(build([10, 5, 15, 3, 7, None, 18]), 7, 15), 32),
        ("bigger tree, 6..10", lambda f: f(build([10, 5, 15, 3, 7, 13, 18, 1, None, 6]), 6, 10), 23),
        ("nothing in range", lambda f: f(build([10, 5, 15]), 11, 14), 0),
    ],
    "delete_node": [
        ("delete 3 (two children)", lambda f: _delete_check(f, [5, 3, 6, 2, 4, None, 7], 3),
         ([2, 4, 5, 6, 7], True)),
        ("delete root 5", lambda f: _delete_check(f, [5, 3, 6, 2, 4, None, 7], 5),
         ([2, 3, 4, 6, 7], True)),
        ("delete leaf 7", lambda f: _delete_check(f, [5, 3, 6, 2, 4, None, 7], 7),
         ([2, 3, 4, 5, 6], True)),
        ("key not present", lambda f: _delete_check(f, [5, 3, 6], 0), ([3, 5, 6], True)),
        ("empty tree", lambda f: _delete_check(f, [], 0), ([], True)),
    ],
    "BSTIterator": [
        ("[7,3,15,None,None,9,20]", lambda c: _iterator(c, [7, 3, 15, None, None, 9, 20]),
         [3, 7, True, 9, True, 15, True, 20, False]),
    ],
    "two_sum_bst": [
        ("[5,3,6,2,4,None,7], 9", lambda f: f(build([5, 3, 6, 2, 4, None, 7]), 9), True),
        ("[5,3,6,2,4,None,7], 28", lambda f: f(build([5, 3, 6, 2, 4, None, 7]), 28), False),
        ("[2,1,3], 4", lambda f: f(build([2, 1, 3]), 4), True),
        ("[1], 2 (same node twice)", lambda f: f(build([1]), 2), False),
    ],
    "recover_tree": [
        ("[1,3,None,None,2]", lambda f: _recover(f, [1, 3, None, None, 2]), [3, 1, None, None, 2]),
        ("[3,1,4,None,None,2]", lambda f: _recover(f, [3, 1, 4, None, None, 2]), [2, 1, 4, None, None, 3]),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())