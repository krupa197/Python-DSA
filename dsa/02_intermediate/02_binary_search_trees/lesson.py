"""
DSA LEVEL 2 - TOPIC 2: BINARY SEARCH TREES (BST)
================================================
Run:  python lesson.py

Prerequisite: 01_binary_trees.

Contents
  1. The BST property
  2. Search, insert, min / max (recursive and iterative)
  3. Delete (the three cases)
  4. Inorder traversal = sorted order
  5. Validating a BST (min / max bounds)
  6. Pattern: k-th smallest (inorder with early stop)
  7. Pattern: floor / ceiling / closest value
  8. Pattern: range queries with pruning
  9. Pattern: building a balanced BST from sorted data
 10. Balance and why it matters (and what Python offers)
 11. How to recognize which pattern to use
"""
from collections import deque

# =================================================================
# 1. THE BST PROPERTY
# =================================================================
# For EVERY node: all values in its LEFT subtree are smaller, and all values
# in its RIGHT subtree are larger.
#
#            8
#          /   \
#         3     10
#        / \      \
#       1   6      14
#          / \     /
#         4   7   13
#
# Searching is like binary search: at each node, go left or right and throw
# away half of the remaining tree. Cost = O(height):
#   balanced tree   -> height ~ log2(n)  -> O(log n)
#   degenerate tree -> height = n        -> O(n)   (e.g. inserting 1,2,3,4,...)
#
# NOTE: checking only "left child < node < right child" is NOT enough.
# In the tree above, 4 must be < 8 too, because it is in 8's left subtree.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# =================================================================
# 2. SEARCH, INSERT, MIN / MAX
# =================================================================
def search(node, target):                 # O(h), iterative: no recursion needed
    while node and node.val != target:
        node = node.left if target < node.val else node.right
    return node


def insert(node, val):                    # O(h), returns the (possibly new) root
    if node is None:
        return TreeNode(val)
    if val < node.val:
        node.left = insert(node.left, val)
    elif val > node.val:
        node.right = insert(node.right, val)
    return node                           # duplicates are ignored here


def min_node(node):                       # keep going left
    while node.left:
        node = node.left
    return node


def max_node(node):                       # keep going right
    while node.right:
        node = node.right
    return node


def inorder(node, out=None):
    out = [] if out is None else out
    if node:
        inorder(node.left, out)
        out.append(node.val)
        inorder(node.right, out)
    return out


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


print("=== 2. Search / insert ===")
root = None
for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    root = insert(root, v)
print("inorder:", inorder(root))
print("search(6):", search(root, 6) is not None, "| search(5):", search(root, 5) is not None)
print("min:", min_node(root).val, "| max:", max_node(root).val, "| height:", height(root))


# =================================================================
# 3. DELETE
# =================================================================
# Find the node, then:
#   a) no children   -> just remove it (return None)
#   b) one child     -> replace the node by that child
#   c) two children  -> copy the value of its INORDER SUCCESSOR (the smallest
#                       value in the right subtree), then delete that
#                       successor from the right subtree (it has no left child,
#                       so that delete is case a or b).
def delete(node, key):                    # O(h)
    if node is None:
        return None
    if key < node.val:
        node.left = delete(node.left, key)
    elif key > node.val:
        node.right = delete(node.right, key)
    else:
        if node.left is None:             # cases a and b
            return node.right
        if node.right is None:
            return node.left
        succ = min_node(node.right)       # case c
        node.val = succ.val
        node.right = delete(node.right, succ.val)
    return node


print("\n=== 3. Delete ===")
for key in [1, 14, 3]:                    # leaf, one child, two children
    root = delete(root, key)
    print(f"delete({key:>2}) -> inorder {inorder(root)}")

# =================================================================
# 4. INORDER = SORTED
# =================================================================
# Inorder visits left subtree, node, right subtree. In a BST that is exactly
# increasing order. This is the most useful BST fact for interviews:
# "sorted", "k-th smallest", "successor" -> think inorder.
print("\n=== 4. Inorder is sorted ===")
print("inorder:", inorder(root), "| sorted?", inorder(root) == sorted(inorder(root)))


# =================================================================
# 5. VALIDATING A BST
# =================================================================
# Pass an allowed range (low, high) DOWN the tree. Going left tightens the
# upper bound; going right tightens the lower bound.
def is_valid_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not low < node.val < high:
        return False
    return (is_valid_bst(node.left, low, node.val)
            and is_valid_bst(node.right, node.val, high))


print("\n=== 5. Validate ===")
#   5
#  / \
# 1   6        6's left child 3 is smaller than 6, but 3 < 5 too: INVALID
#    / \
#   3   7
bad = TreeNode(5, TreeNode(1), TreeNode(6, TreeNode(3), TreeNode(7)))
print("valid(root):", is_valid_bst(root), "| valid(bad):", is_valid_bst(bad))


# =================================================================
# 6. K-TH SMALLEST
# =================================================================
# Iterative inorder, stop at the k-th visit: O(h + k), no full list needed.
def kth_smallest(node, k):
    stack = []
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    return None


print("\n=== 6. k-th smallest ===")
print("values:", inorder(root), "| 1st:", kth_smallest(root, 1), "| 3rd:", kth_smallest(root, 3))


# =================================================================
# 7. FLOOR / CEILING / CLOSEST
# =================================================================
# Walk down like a search, remembering the best candidate seen.
#   floor(x)   = largest value <= x
#   ceiling(x) = smallest value >= x
def floor_val(node, x):
    best = None
    while node:
        if node.val == x:
            return x
        if node.val < x:
            best = node.val               # a candidate; maybe a bigger one is right
            node = node.right
        else:
            node = node.left
    return best


def ceiling_val(node, x):
    best = None
    while node:
        if node.val == x:
            return x
        if node.val > x:
            best = node.val
            node = node.left
        else:
            node = node.right
    return best


print("\n=== 7. Floor / ceiling ===")
print("values:", inorder(root))
for x in [5, 9, 2, 15]:
    print(f"  x={x:>2}: floor={floor_val(root, x)}, ceiling={ceiling_val(root, x)}")


# =================================================================
# 8. RANGE QUERIES WITH PRUNING
# =================================================================
# Sum of values in [lo, hi]. If node.val < lo, the whole LEFT subtree is
# smaller too: skip it. That pruning is what makes BSTs fast.
def range_sum(node, lo, hi):
    if node is None:
        return 0
    if node.val < lo:
        return range_sum(node.right, lo, hi)
    if node.val > hi:
        return range_sum(node.left, lo, hi)
    return node.val + range_sum(node.left, lo, hi) + range_sum(node.right, lo, hi)


print("\n=== 8. Range sum ===")
print("range_sum(4, 10) =", range_sum(root, 4, 10), "(4 + 6 + 7 + 8 + 10)")


# =================================================================
# 9. BALANCED BST FROM SORTED DATA
# =================================================================
# Pick the MIDDLE as root, recurse on both halves -> height ~ log2(n).
def sorted_to_bst(arr, lo=0, hi=None):
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return None
    mid = (lo + hi) // 2
    return TreeNode(arr[mid], sorted_to_bst(arr, lo, mid - 1), sorted_to_bst(arr, mid + 1, hi))


def level_order(node):
    out, q = [], deque([node] if node else [])
    while q:
        out.append([n.val for n in q])
        q = deque(c for n in q for c in (n.left, n.right) if c)
    return out


print("\n=== 9. Balanced from sorted ===")
balanced = sorted_to_bst(list(range(1, 16)))
print("1..15 levels:", level_order(balanced), "| height:", height(balanced))

# =================================================================
# 10. BALANCE
# =================================================================
print("\n=== 10. Why balance matters ===")
chain = None
for v in range(1, 101):                   # sorted input -> every node goes right
    chain = insert(chain, v)
print("insert 1..100 in order -> height", height(chain), "(a linked list!)")
print("balanced build of 1..100 -> height", height(sorted_to_bst(list(range(1, 101)))))
# Self-balancing trees (AVL, Red-Black) rotate nodes after inserts/deletes to
# keep the height O(log n). You rarely code them in interviews, but know that:
#   - Java TreeMap / C++ std::map are red-black trees.
#   - Python has NO built-in balanced BST. In practice use:
#       * bisect on a sorted list (O(log n) search, O(n) insert)
#       * heapq if you only need the min / max
#       * the third-party 'sortedcontainers.SortedList' (O(log n) everything)

# =================================================================
# 11. WHICH PATTERN?
# =================================================================
#   "BST" + find / insert                     -> walk left or right, O(h)
#   "is it a valid BST"                       -> pass (low, high) bounds down
#   "k-th smallest", "sorted", "successor"    -> inorder traversal
#   "closest", "floor", "ceiling"             -> search while tracking the best
#   "values in a range"                       -> recurse with pruning
#   "build from sorted array"                 -> middle element is the root
#   "LCA in a BST"                            -> both smaller: go left; both
#                                                larger: go right; else here
print("\nDone. Now open exercises.py!")