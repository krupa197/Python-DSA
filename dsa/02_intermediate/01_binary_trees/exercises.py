"""
BINARY TREES - EXERCISES
========================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Use the 7-step method from dsa/00_problem_solving/lesson.md.
For EVERY recursive solution, write these three lines first, as comments:
    # base case: f(None) = ...
    # trust:     left = f(node.left), right = f(node.right)
    # combine:   f(node) = ...

Trees in the examples use LeetCode level-order format: [1, 2, 3, None, 5]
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

# 1. Maximum depth = number of nodes on the longest root-to-leaf path.
#    max_depth([3, 9, 20, None, None, 15, 7]) -> 3       max_depth([]) -> 0
#    Hint 1: base case: an empty tree has depth 0.
#    Hint 2: 1 + the deeper of the two subtrees.
def max_depth(root):
    raise NotImplementedError


# 2. Invert (mirror) the tree: swap every node's left and right children.
#    Return the root.
#    invert_tree([4, 2, 7, 1, 3, 6, 9]) -> [4, 7, 2, 9, 6, 3, 1]
#    Hint 1: swap the children of the root, then invert both subtrees.
def invert_tree(root):
    raise NotImplementedError


# 3. Count the leaves (nodes with no children).
#    count_leaves([1, 2, 3, 4, 5, None, 6]) -> 3
#    Hint 1: there are TWO base cases: None (0) and a leaf (1).
def count_leaves(root):
    raise NotImplementedError


# =================================================================
# CORE
# =================================================================

# 4. Level-order traversal: a list of levels, each a list of values.
#    level_order([3, 9, 20, None, None, 15, 7]) -> [[3], [9, 20], [15, 7]]
#    Hint 1: BFS with a deque.
#    Hint 2: freeze len(queue) at the start of each level.
def level_order(root):
    raise NotImplementedError


# 5. Right side view: the values you see looking at the tree from the right
#    (the LAST node of every level).
#    right_side_view([1, 2, 3, None, 5, None, 4]) -> [1, 3, 4]
#    Hint 1: it is problem 4, keeping only one value per level.
#    Hint 2: careful with [1, 2, 3, 4]: the answer is [1, 3, 4] (4 is on the left!).
def right_side_view(root):
    raise NotImplementedError


# 6. Is there a ROOT-TO-LEAF path whose values add up to target?
#    has_path_sum([5,4,8,11,None,13,4,7,2,None,None,None,1], 22) -> True
#    Hint 1: pass the REMAINING target down: target - node.val.
#    Hint 2: only check "remaining == 0" at a LEAF. An empty tree -> False.
def has_path_sum(root, target):
    raise NotImplementedError


# 7. Is the tree a mirror of itself (symmetric around its center)?
#    is_symmetric([1, 2, 2, 3, 4, 4, 3]) -> True
#    Hint 1: compare the left subtree with the right subtree.
#    Hint 2: a helper mirror(a, b): outer pair (a.left, b.right) and
#            inner pair (a.right, b.left) must both be mirrors.
def is_symmetric(root):
    raise NotImplementedError


# 8. Diameter: number of EDGES on the longest path between any two nodes.
#    The path does not have to pass through the root.
#    diameter([1, 2, 3, 4, 5]) -> 3      (4 -> 2 -> 1 -> 3)
#    Target: O(n).
#    Hint 1: the longest path THROUGH a node = height(left) + height(right).
#    Hint 2: a helper returns the height, and updates a 'best' variable on
#            the side (nonlocal).
def diameter(root):
    raise NotImplementedError


# =================================================================
# CHALLENGE
# =================================================================

# 9. Lowest common ancestor of the nodes with values p and q (both exist,
#    values are unique). Return the ancestor's VALUE.
#    lca([3,5,1,6,2,0,8,None,None,7,4], 5, 4) -> 5   (a node is its own ancestor)
#    Hint 1: what should the function return from a subtree that contains
#            p, q, or neither?
#    Hint 2: if both the left and right subtrees report something, the
#            current node is the answer.
def lca(root, p, q):
    raise NotImplementedError


# 10. Maximum path sum: the largest sum of node values along ANY path
#     (at least one node, it can start and end anywhere). Values can be negative.
#     max_path_sum([-10, 9, 20, None, None, 15, 7]) -> 42   (15 -> 20 -> 7)
#     Hint 1: like the diameter: a path through a node uses left gain + node + right gain.
#     Hint 2: a helper returns the best "one-sided" gain to the parent:
#             node.val + max(0, left_gain, right_gain). A negative gain is
#             worth 0 (just don't go that way).
def max_path_sum(root):
    raise NotImplementedError


# 11. Rebuild a tree from its preorder and inorder traversals (values unique).
#     build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]) -> [3, 9, 20, None, None, 15, 7]
#     Target: O(n).
#     Hint 1: preorder[0] is the root. In inorder, everything left of the root
#             is the left subtree, everything right of it is the right subtree.
#     Hint 2: a dict value -> inorder index makes the split O(1). Recurse on
#             index ranges instead of slicing lists.
def build_tree(preorder, inorder):
    raise NotImplementedError


# 12. Serialize a tree to a string and back.
#     deserialize(serialize(root)) must rebuild the exact same tree.
#     Any format works, e.g. preorder with "#" for missing children:
#     [1, 2, 3, None, None, 4, 5] -> "1,2,#,#,3,4,#,#,5,#,#"
#     Hint 1: preorder with markers for None is enough to rebuild uniquely.
#     Hint 2: to deserialize, read the tokens with an iterator; a recursive
#             helper takes the next token: "#" -> None, else build the node
#             and its left and right subtrees.
class Codec:
    def serialize(self, root):
        raise NotImplementedError

    def deserialize(self, data):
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


def _codec(cls, values):
    c = cls()
    data = c.serialize(build(values))
    if not isinstance(data, str):
        return "serialize must return a str"
    return to_list(cls().deserialize(data))


LCA_TREE = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]

TESTS = {
    "max_depth": [
        ("[3,9,20,None,None,15,7]", lambda f: f(build([3, 9, 20, None, None, 15, 7])), 3),
        ("[1,None,2]", lambda f: f(build([1, None, 2])), 2),
        ("[]", lambda f: f(None), 0),
    ],
    "invert_tree": [
        ("[4,2,7,1,3,6,9]", lambda f: to_list(f(build([4, 2, 7, 1, 3, 6, 9]))), [4, 7, 2, 9, 6, 3, 1]),
        ("[2,1,3]", lambda f: to_list(f(build([2, 1, 3]))), [2, 3, 1]),
        ("[]", lambda f: to_list(f(None)), []),
    ],
    "count_leaves": [
        ("[1,2,3,4,5,None,6]", lambda f: f(build([1, 2, 3, 4, 5, None, 6])), 3),
        ("[1]", lambda f: f(build([1])), 1),
        ("[]", lambda f: f(None), 0),
    ],
    "level_order": [
        ("[3,9,20,None,None,15,7]", lambda f: f(build([3, 9, 20, None, None, 15, 7])),
         [[3], [9, 20], [15, 7]]),
        ("[1]", lambda f: f(build([1])), [[1]]),
        ("[]", lambda f: f(None), []),
    ],
    "right_side_view": [
        ("[1,2,3,None,5,None,4]", lambda f: f(build([1, 2, 3, None, 5, None, 4])), [1, 3, 4]),
        ("[1,2,3,4]", lambda f: f(build([1, 2, 3, 4])), [1, 3, 4]),
        ("[]", lambda f: f(None), []),
    ],
    "has_path_sum": [
        ("example, 22", lambda f: f(build([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]), 22), True),
        ("[1,2,3], 5", lambda f: f(build([1, 2, 3]), 5), False),
        ("[1,2], 1 (1 is not a leaf)", lambda f: f(build([1, 2]), 1), False),
        ("[], 0", lambda f: f(None, 0), False),
    ],
    "is_symmetric": [
        ("[1,2,2,3,4,4,3]", lambda f: f(build([1, 2, 2, 3, 4, 4, 3])), True),
        ("[1,2,2,None,3,None,3]", lambda f: f(build([1, 2, 2, None, 3, None, 3])), False),
        ("[1]", lambda f: f(build([1])), True),
    ],
    "diameter": [
        ("[1,2,3,4,5]", lambda f: f(build([1, 2, 3, 4, 5])), 3),
        ("[1,2]", lambda f: f(build([1, 2])), 1),
        ("not through root", lambda f: f(build([1, 2, None, 3, 4, 5, None, None, 6])), 4),
    ],
    "lca": [
        ("5 and 1", lambda f: f(build(LCA_TREE), 5, 1), 3),
        ("5 and 4", lambda f: f(build(LCA_TREE), 5, 4), 5),
        ("7 and 8", lambda f: f(build(LCA_TREE), 7, 8), 3),
        ("7 and 4", lambda f: f(build(LCA_TREE), 7, 4), 2),
    ],
    "max_path_sum": [
        ("[1,2,3]", lambda f: f(build([1, 2, 3])), 6),
        ("[-10,9,20,None,None,15,7]", lambda f: f(build([-10, 9, 20, None, None, 15, 7])), 42),
        ("[-3]", lambda f: f(build([-3])), -3),
        ("[2,-1]", lambda f: f(build([2, -1])), 2),
    ],
    "build_tree": [
        ("example", lambda f: to_list(f([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])), [3, 9, 20, None, None, 15, 7]),
        ("single", lambda f: to_list(f([-1], [-1])), [-1]),
        ("left chain", lambda f: to_list(f([3, 2, 1], [1, 2, 3])), [3, 2, None, 1]),
    ],
    "Codec": [
        ("[1,2,3,None,None,4,5]", lambda c: _codec(c, [1, 2, 3, None, None, 4, 5]), [1, 2, 3, None, None, 4, 5]),
        ("negative values", lambda c: _codec(c, [-1, -20, 300]), [-1, -20, 300]),
        ("empty tree", lambda c: _codec(c, []), []),
    ],
}

if __name__ == "__main__":
    run_tests(TESTS, globals())