"""
BINARY TREES - SOLUTIONS (look only after trying exercises.py!)
===============================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from collections import deque

from exercises import TESTS, TreeNode   # same tests and node class
from grader import run_tests            # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Max depth - O(n).
#    base: f(None) = 0 | combine: 1 + max(left, right)
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# 2. Invert - O(n). Swap the children, then invert each subtree.
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# 3. Count leaves - O(n). Two base cases: empty (0) and a leaf (1).
def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)


# ---------------- CORE ----------------

# 4. Level order - O(n). BFS; len(q) at the start of a round = size of that level.
def level_order(root):
    if root is None:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out


# 5. Right side view - O(n). The last node of each BFS level is visible.
#    (A DFS that visits right before left and records the first node at each
#    new depth also works.)
def right_side_view(root):
    return [level[-1] for level in level_order(root)]


# 6. Path sum - O(n). Pass the remaining target DOWN.
#    Check for 0 only at a leaf: [1, 2] with target 1 is False, because
#    node 1 is not a leaf.
def has_path_sum(root, target):
    if root is None:
        return False
    remaining = target - root.val
    if root.left is None and root.right is None:
        return remaining == 0
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)


# 7. Symmetric - O(n). Two subtrees are mirrors if their roots match,
#    outer children are mirrors and inner children are mirrors.
def is_symmetric(root):
    def mirror(a, b):
        if a is None or b is None:
            return a is b
        return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)

    return root is None or mirror(root.left, root.right)


# 8. Diameter - O(n). Return the HEIGHT to the parent; record the best
#    left_height + right_height (edges through this node) on the side.
def diameter(root):
    best = 0

    def height(node):
        nonlocal best
        if node is None:
            return 0
        left, right = height(node.left), height(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    height(root)
    return best


# ---------------- CHALLENGE ----------------

# 9. Lowest common ancestor - O(n).
#    Each call returns: the node p or q if found in this subtree (or the LCA
#    once found), else None. Found on both sides -> this node is the LCA.
def lca(root, p, q):
    def find(node):
        if node is None or node.val in (p, q):
            return node
        left, right = find(node.left), find(node.right)
        if left and right:
            return node
        return left or right

    return find(root).val


# 10. Maximum path sum - O(n). Same shape as the diameter:
#     return the best ONE-SIDED gain upward; record the best two-sided path.
#     Negative gains are replaced by 0 (simply don't extend that way).
#     Start best at -inf so an all-negative tree returns its largest value.
def max_path_sum(root):
    best = float("-inf")

    def gain(node):
        nonlocal best
        if node is None:
            return 0
        left = max(0, gain(node.left))
        right = max(0, gain(node.right))
        best = max(best, node.val + left + right)   # path that bends here
        return node.val + max(left, right)          # path that continues up

    gain(root)
    return best


# 11. Build from preorder + inorder - O(n).
#     preorder gives roots in order of use; inorder tells how many nodes go
#     left. A dict makes each root lookup O(1); index ranges avoid slicing.
def build_tree(preorder, inorder):
    index = {v: i for i, v in enumerate(inorder)}
    next_root = iter(preorder)

    def build(lo, hi):                 # build from inorder[lo..hi]
        if lo > hi:
            return None
        val = next(next_root)
        node = TreeNode(val)
        mid = index[val]
        node.left = build(lo, mid - 1)   # preorder: left subtree comes first
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder) - 1)


# 12. Serialize / deserialize - O(n) both ways.
#     Preorder with "#" for every missing child records the shape exactly,
#     so reading the tokens back in the same order rebuilds the tree.
class Codec:
    def serialize(self, root):
        out = []

        def walk(node):
            if node is None:
                out.append("#")
                return
            out.append(str(node.val))
            walk(node.left)
            walk(node.right)

        walk(root)
        return ",".join(out)

    def deserialize(self, data):
        tokens = iter(data.split(","))

        def read():
            tok = next(tokens)
            if tok == "#":
                return None
            node = TreeNode(int(tok))
            node.left = read()
            node.right = read()
            return node

        return read()


if __name__ == "__main__":
    run_tests(TESTS, globals())