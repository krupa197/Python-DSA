"""
DSA LEVEL 2 - TOPIC 1: BINARY TREES
===================================
Run:  python lesson.py

Prerequisite: all of 01_basic (especially recursion, stacks, queues).

Contents
  1. Vocabulary (root, leaf, height, depth, ...)
  2. The TreeNode class and building trees from a list
  3. DFS traversals: preorder, inorder, postorder (recursive)
  4. The same traversals with an explicit stack
  5. BFS: level-order traversal
  6. THE recursive recipe: "ask the children, then combine"
  7. Pattern: passing information DOWN (path sums, depth)
  8. Pattern: returning information UP (height, balanced, diameter)
  9. Pattern: comparing two trees (same tree, mirror)
 10. Lowest common ancestor
 11. How to recognize which pattern to use
"""
from collections import deque

# =================================================================
# 1. VOCABULARY
# =================================================================
#             1          <- root (no parent)               depth 0
#           /   \
#          2     3       <- 2 is the parent of 4 and 5     depth 1
#         / \     \
#        4   5     6     <- 4, 5, 6 are LEAVES (no children) depth 2
#
#  binary tree : every node has at most 2 children (left, right)
#  depth(node) : number of edges from the root down to the node
#  height      : number of NODES on the longest root-to-leaf path (here 3)
#                (some books count edges instead; be consistent)
#  subtree     : a node together with everything below it
#
# Trees are naturally RECURSIVE: a tree is a root plus a left subtree and a
# right subtree, which are trees themselves. Almost every tree solution is
# a recursive function that trusts itself on the subtrees.


# =================================================================
# 2. TreeNode AND BUILDING TREES
# =================================================================
class TreeNode:                       # exactly the LeetCode definition
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(values):
    """Build from LeetCode level-order format: [1, 2, 3, None, 5]
    None means "no node here". Children are listed level by level."""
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


def draw(node, prefix="", is_left=None):
    """Print a tree sideways (right subtree on top)."""
    if node is None:
        return
    draw(node.right, prefix + ("|   " if is_left else "    "), False)
    connector = "" if is_left is None else ("\\-- " if is_left else "/-- ")
    print(prefix + connector + str(node.val))
    draw(node.left, prefix + ("    " if is_left in (None, True) else "|   "), True)


tree = build([1, 2, 3, 4, 5, None, 6])
print("=== 2. The example tree (drawn sideways, root on the left) ===")
draw(tree)

# =================================================================
# 3. DFS TRAVERSALS (recursive)
# =================================================================
#  preorder : node, left, right   -> copy a tree, print a folder structure
#  inorder  : left, node, right   -> SORTED order in a binary search tree
#  postorder: left, right, node   -> delete a tree, compute sizes bottom-up
print("\n=== 3. Recursive traversals ===")


def preorder(node, out):
    if node:
        out.append(node.val)
        preorder(node.left, out)
        preorder(node.right, out)
    return out


def inorder(node, out):
    if node:
        inorder(node.left, out)
        out.append(node.val)
        inorder(node.right, out)
    return out


def postorder(node, out):
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.val)
    return out


print("preorder :", preorder(tree, []))
print("inorder  :", inorder(tree, []))
print("postorder:", postorder(tree, []))

# =================================================================
# 4. TRAVERSALS WITH AN EXPLICIT STACK
# =================================================================
# Useful when the tree is very deep (Python's recursion limit is ~1000).
print("\n=== 4. Iterative traversals ===")


def preorder_iter(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:                 # push right FIRST so left is popped first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def inorder_iter(root):
    out, stack, cur = [], [], root
    while cur or stack:
        while cur:                     # go as far left as possible
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()              # visit
        out.append(cur.val)
        cur = cur.right                # then handle the right subtree
    return out


print("preorder_iter:", preorder_iter(tree))
print("inorder_iter :", inorder_iter(tree))

# =================================================================
# 5. BFS: LEVEL ORDER
# =================================================================
print("\n=== 5. Level order ===")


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


print("level_order:", level_order(tree))

# =================================================================
# 6. THE RECURSIVE RECIPE
# =================================================================
# To solve f(node):
#   1. BASE CASE: what is f(None)?          (usually 0, True, or None)
#   2. TRUST: assume f(node.left) and f(node.right) already work.
#   3. COMBINE: build f(node) from the node's value and the two answers.
# Do NOT try to trace the whole recursion in your head. Check the base case
# and ONE combine step; the rest follows (this is "the leap of faith").
print("\n=== 6. The recipe ===")


def count_nodes(node):
    if node is None:                   # 1. base case
        return 0
    left = count_nodes(node.left)      # 2. trust the children
    right = count_nodes(node.right)
    return 1 + left + right            # 3. combine


def tree_sum(node):
    return 0 if node is None else node.val + tree_sum(node.left) + tree_sum(node.right)


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


print("count:", count_nodes(tree), "| sum:", tree_sum(tree), "| height:", height(tree))

# =================================================================
# 7. PASSING INFORMATION DOWN
# =================================================================
# Some answers depend on the PATH from the root: give the function an extra
# parameter that carries what has been collected so far.
print("\n=== 7. Information flowing down ===")


def root_to_leaf_paths(node, path=()):
    if node is None:
        return []
    path = path + (node.val,)
    if node.left is None and node.right is None:     # a leaf: a full path
        return [list(path)]
    return root_to_leaf_paths(node.left, path) + root_to_leaf_paths(node.right, path)


def has_path_sum(node, target):
    if node is None:
        return False
    remaining = target - node.val
    if node.left is None and node.right is None:
        return remaining == 0
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)


print("paths:", root_to_leaf_paths(tree))
print("has_path_sum(8):", has_path_sum(tree, 8), "| has_path_sum(9):", has_path_sum(tree, 9))

# =================================================================
# 8. RETURNING INFORMATION UP (and a global best)
# =================================================================
# Sometimes the function must RETURN one thing (e.g. height) while you
# RECORD another thing on the side (e.g. the best diameter seen).
# The longest path through a node = height(left) + height(right) edges.
print("\n=== 8. Information flowing up ===")


def diameter(root):
    best = 0

    def h(node):
        nonlocal best
        if node is None:
            return 0
        left, right = h(node.left), h(node.right)
        best = max(best, left + right)        # path through this node (edges)
        return 1 + max(left, right)           # what the PARENT needs

    h(root)
    return best


def is_balanced(root):
    """Balanced: at every node, the subtree heights differ by at most 1.
    Return -1 as a signal for "unbalanced" so each node is visited once (O(n))."""
    def check(node):
        if node is None:
            return 0
        left, right = check(node.left), check(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(root) != -1


print("diameter:", diameter(tree), "| balanced:", is_balanced(tree),
      "| chain balanced:", is_balanced(build([1, 2, None, 3])))

# =================================================================
# 9. COMPARING TWO TREES
# =================================================================
print("\n=== 9. Two trees at once ===")


def same_tree(a, b):
    if a is None or b is None:
        return a is b                          # both empty -> True
    return a.val == b.val and same_tree(a.left, b.left) and same_tree(a.right, b.right)


def is_mirror(a, b):
    if a is None or b is None:
        return a is b
    return a.val == b.val and is_mirror(a.left, b.right) and is_mirror(a.right, b.left)


sym = build([1, 2, 2, 3, 4, 4, 3])
print("same_tree(tree, copy):", same_tree(tree, build([1, 2, 3, 4, 5, None, 6])))
print("symmetric:", is_mirror(sym.left, sym.right), "| tree symmetric:", is_mirror(tree.left, tree.right))

# =================================================================
# 10. LOWEST COMMON ANCESTOR
# =================================================================
# The deepest node that has both p and q below it (a node counts as its own
# descendant). Return "what I found" upward:
#   - found p or q here         -> return this node
#   - found something on BOTH sides -> this node is the LCA
#   - otherwise pass up whichever side found something
print("\n=== 10. Lowest common ancestor ===")


def lca(node, p, q):
    if node is None or node.val in (p, q):
        return node
    left = lca(node.left, p, q)
    right = lca(node.right, p, q)
    if left and right:
        return node
    return left or right


print("lca(4, 5) =", lca(tree, 4, 5).val, "| lca(4, 6) =", lca(tree, 4, 6).val,
      "| lca(2, 4) =", lca(tree, 2, 4).val)

# =================================================================
# 11. WHICH PATTERN?
# =================================================================
#   count / sum / height / max of a tree          -> recipe: combine children
#   "root-to-leaf path", "depth of each node"     -> pass info DOWN as a parameter
#   "diameter", "max path sum", "balanced"        -> return one thing UP, track best
#   "level", "row", "left/right view", "zigzag"   -> BFS with a level loop
#   "same", "symmetric", "subtree of"             -> recurse on two trees together
#   "ancestor", "distance between nodes"          -> LCA
#   very deep trees                               -> iterative with a stack
print("\nDone. Now open exercises.py!")