"""
BINARY SEARCH TREES - SOLUTIONS (look only after trying exercises.py!)
======================================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from exercises import TESTS, TreeNode   # same tests and node class
from grader import run_tests            # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Search - O(h). The ordering says which ONE side can contain val.
def search_bst(root, val):
    node = root
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node


# 2. Insert - O(h). Walk down to the empty spot where val belongs.
def insert_bst(root, val):
    new = TreeNode(val)
    if root is None:
        return new
    node = root
    while True:
        if val < node.val:
            if node.left is None:
                node.left = new
                return root
            node = node.left
        else:
            if node.right is None:
                node.right = new
                return root
            node = node.right


# 3. Min and max - O(h). Smallest = leftmost node, largest = rightmost node.
def min_max(root):
    lo = hi = root
    while lo.left:
        lo = lo.left
    while hi.right:
        hi = hi.right
    return lo.val, hi.val


# ---------------- CORE ----------------

# 4. Validate - O(n). Every node must lie strictly inside the range allowed
#    by ALL its ancestors, not just its parent.
def is_valid_bst(root):
    def ok(node, low, high):
        if node is None:
            return True
        if not low < node.val < high:
            return False
        return ok(node.left, low, node.val) and ok(node.right, node.val, high)

    return ok(root, float("-inf"), float("inf"))


# 5. k-th smallest - O(h + k). Iterative inorder that stops at visit k.
def kth_smallest(root, k):
    stack, node = [], root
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


# 6. LCA in a BST - O(h), O(1) space.
#    Both smaller -> go left. Both larger -> go right. Otherwise they split
#    here (or one of them IS this node), so this is the LCA.
def lca_bst(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val
    return None


# 7. Sorted array -> balanced BST - O(n). The middle element is the root,
#    so both halves differ in size by at most 1, at every level.
def sorted_array_to_bst(nums):
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        return TreeNode(nums[mid], build(lo, mid - 1), build(mid + 1, hi))

    return build(0, len(nums) - 1)


# 8. Range sum - visits only the parts of the tree that can be in range.
def range_sum_bst(root, low, high):
    if root is None:
        return 0
    if root.val < low:                     # this node and its left side are too small
        return range_sum_bst(root.right, low, high)
    if root.val > high:                    # this node and its right side are too big
        return range_sum_bst(root.left, low, high)
    return root.val + range_sum_bst(root.left, low, high) + range_sum_bst(root.right, low, high)


# ---------------- CHALLENGE ----------------

# 9. Delete - O(h). Three cases:
#    no child / one child -> return the other child (possibly None)
#    two children -> take the inorder successor's value (leftmost of the
#    right subtree), then delete that successor from the right subtree.
def delete_node(root, key):
    if root is None:
        return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        succ = root.right
        while succ.left:
            succ = succ.left
        root.val = succ.val
        root.right = delete_node(root.right, succ.val)
    return root


# 10. BST iterator - O(h) memory, amortized O(1) per next().
#     The stack holds the path of nodes still to visit (a "left spine").
#     Each node is pushed and popped exactly once over the whole iteration.
class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self):
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val

    def has_next(self):
        return bool(self.stack)


# 11. Two sum in a BST - O(n) time, O(n) space.
#     Any traversal + a set of values seen so far. Checking BEFORE adding
#     means one node is never paired with itself (the [1], k=2 test).
def two_sum_bst(root, k):
    seen = set()
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        if k - node.val in seen:
            return True
        seen.add(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return False


# 12. Recover a swapped BST - O(n) time, O(h) space.
#     In the inorder sequence, find the "drops" (prev.val > node.val).
#     first = prev at the FIRST drop, second = node at the LAST drop.
#     (Adjacent swap -> one drop; far-apart swap -> two drops.)
def recover_tree(root):
    first = second = prev = None
    stack, node = [], root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if prev and prev.val > node.val:
            if first is None:
                first = prev
            second = node
        prev = node
        node = node.right
    first.val, second.val = second.val, first.val


if __name__ == "__main__":
    run_tests(TESTS, globals())