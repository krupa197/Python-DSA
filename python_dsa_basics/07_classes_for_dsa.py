"""
LESSON 07 - Classes for DSA
===========================
Run:  python 07_classes_for_dsa.py

A class is a blueprint for your own type. In DSA you use classes to build
NODES and connect them: linked lists, trees and graphs. LeetCode gives you
classes like ListNode and TreeNode, so you must be comfortable with them.
"""
from collections import deque
import heapq

# ---------------------------------------------------------------
# 1. CLASS BASICS
# ---------------------------------------------------------------
print("--- 1. Class basics ---")


class Point:
    def __init__(self, x, y):      # constructor: runs when you call Point(...)
        self.x = x                 # 'self' is the object being created
        self.y = y

    def dist2(self, other):        # a method: a function that belongs to the class
        return (self.x - other.x) ** 2 + (self.y - other.y) ** 2

    def __repr__(self):            # how the object prints
        return f"Point({self.x}, {self.y})"


p = Point(1, 2)
q = Point(4, 6)
print(p, q, "squared distance =", p.dist2(q))
p.x = 10                           # attributes are mutable
print("after p.x = 10:", p)

# ---------------------------------------------------------------
# 2. SINGLY LINKED LIST
# ---------------------------------------------------------------
# Each node stores a value and a REFERENCE to the next node.
#   head -> [1] -> [2] -> [3] -> None
print("\n--- 2. Linked list ---")


class ListNode:                    # exactly the LeetCode definition
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = ListNode()             # DUMMY HEAD trick: avoids special cases
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_pylist(head):
    out = []
    cur = head
    while cur:                     # walk until we fall off the end (None)
        out.append(cur.val)
        cur = cur.next
    return out


def reverse_list(head):            # THE classic linked list problem, O(n)
    prev = None
    cur = head
    while cur:
        nxt = cur.next             # 1. save the next node
        cur.next = prev            # 2. reverse the pointer
        prev = cur                 # 3. move prev forward
        cur = nxt                  # 4. move cur forward
    return prev                    # prev is the new head


def middle(head):                  # fast/slow pointers
    slow = fast = head
    while fast and fast.next:
        slow = slow.next           # 1 step
        fast = fast.next.next      # 2 steps
    return slow


head = build_list([1, 2, 3, 4, 5])
print("list    :", to_pylist(head))
print("middle  :", middle(head).val)
head = reverse_list(head)
print("reversed:", to_pylist(head))

# Insert after the first node, delete the next node: O(1) once you're there
head.next = ListNode(99, head.next)
print("insert 99 after head:", to_pylist(head))
head.next = head.next.next
print("delete it again     :", to_pylist(head))

# ---------------------------------------------------------------
# 3. A LINKED LIST CLASS WITH DUNDER METHODS
# ---------------------------------------------------------------
print("\n--- 3. LinkedList class ---")


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def push_front(self, val):     # O(1)  (a Python list's insert(0) is O(n))
        self.head = ListNode(val, self.head)
        self.size += 1

    def pop_front(self):
        if self.head is None:
            raise IndexError("pop from empty list")
        val = self.head.val
        self.head = self.head.next
        self.size -= 1
        return val

    def __len__(self):             # enables len(ll)
        return self.size

    def __iter__(self):            # enables: for x in ll
        cur = self.head
        while cur:
            yield cur.val
            cur = cur.next

    def __contains__(self, val):   # enables: val in ll
        return any(x == val for x in self)

    def __repr__(self):
        return " -> ".join(map(str, self)) + " -> None"


ll = LinkedList()
for v in [3, 2, 1]:
    ll.push_front(v)
print(ll, "| len =", len(ll), "| 2 in ll:", 2 in ll)
print("pop_front ->", ll.pop_front(), "|", ll)

# ---------------------------------------------------------------
# 4. BINARY TREE
# ---------------------------------------------------------------
#         4
#        / \
#       2   6
#      / \   \
#     1   3   7
print("\n--- 4. Binary tree ---")


class TreeNode:                    # exactly the LeetCode definition
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


root = TreeNode(4,
                TreeNode(2, TreeNode(1), TreeNode(3)),
                TreeNode(6, None, TreeNode(7)))


def inorder(node):                 # left, root, right  (sorted order for a BST)
    if node is None:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)


def preorder(node):                # root, left, right
    if node is None:
        return []
    return [node.val] + preorder(node.left) + preorder(node.right)


def height(node):                  # most tree problems look like this
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def level_order(root):             # BFS on a tree, using a queue
    if root is None:
        return []
    levels, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):    # process exactly one level
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(level)
    return levels


print("inorder    :", inorder(root))
print("preorder   :", preorder(root))
print("height     :", height(root))
print("level order:", level_order(root))


# Binary SEARCH tree insert / search: left < node < right
def bst_insert(node, val):
    if node is None:
        return TreeNode(val)
    if val < node.val:
        node.left = bst_insert(node.left, val)
    else:
        node.right = bst_insert(node.right, val)
    return node


def bst_search(node, val):         # O(height) -> O(log n) if balanced
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node is not None


bst = None
for v in [8, 3, 10, 1, 6, 14]:
    bst = bst_insert(bst, v)
print("BST inorder:", inorder(bst), "| has 6:", bst_search(bst, 6),
      "| has 7:", bst_search(bst, 7))

# ---------------------------------------------------------------
# 5. WRAPPING A DATA STRUCTURE IN A CLASS (Stack / MinStack)
# ---------------------------------------------------------------
print("\n--- 5. MinStack ---")


class MinStack:
    """Stack that also returns its minimum in O(1)."""

    def __init__(self):
        self.items = []
        self.mins = []             # mins[-1] = min of everything in the stack

    def push(self, x):
        self.items.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def pop(self):
        self.mins.pop()
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return self.mins[-1]


ms = MinStack()
for x in [5, 3, 7, 2]:
    ms.push(x)
print("min:", ms.get_min(), "| pop ->", ms.pop(), "| min now:", ms.get_min())

# ---------------------------------------------------------------
# 6. OBJECTS IN A HEAP: define __lt__ (or use tuples)
# ---------------------------------------------------------------
print("\n--- 6. Objects in a heap ---")


class Task:
    def __init__(self, priority, name):
        self.priority = priority
        self.name = name

    def __lt__(self, other):       # heapq compares with '<'
        return self.priority < other.priority

    def __repr__(self):
        return f"Task({self.priority}, {self.name!r})"


heap = []
for t in [Task(3, "test"), Task(1, "plan"), Task(2, "code")]:
    heapq.heappush(heap, t)
print("in priority order:", [heapq.heappop(heap) for _ in range(len(heap))])

# Without __lt__, pushing two ListNodes with equal priority would crash.
# Common fix: push (priority, counter, node) so ties use the counter.

# ---------------------------------------------------------------
# 7. GRAPH CLASS
# ---------------------------------------------------------------
print("\n--- 7. Graph ---")


class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v):      # undirected
        self.adj.setdefault(u, []).append(v)
        self.adj.setdefault(v, []).append(u)

    def dfs(self, start):
        seen, order = set(), []

        def visit(node):
            seen.add(node)
            order.append(node)
            for nbr in self.adj.get(node, []):
                if nbr not in seen:
                    visit(nbr)

        visit(start)
        return order


g = Graph()
for u, v in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]:
    g.add_edge(u, v)
print("adjacency:", g.adj)
print("DFS from 1:", g.dfs(1))

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Add an append(val) method to LinkedList (keep a tail pointer for O(1)).
# 2. Write has_cycle(head) using fast/slow pointers.
# 3. Write count_leaves(root) for the TreeNode tree above (answer: 3).
# 4. Write a Queue class using two stacks (in_stack, out_stack).