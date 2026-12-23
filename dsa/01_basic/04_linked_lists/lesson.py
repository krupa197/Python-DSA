"""
DSA LEVEL 1 - TOPIC 4: LINKED LISTS
===================================
Run:  python lesson.py

Prerequisite: 01_arrays, python_dsa_basics/07_classes_for_dsa.py

Contents
  1. What a linked list is (and how it differs from an array)
  2. A singly linked list from scratch
  3. Traversal and the "draw the pointers" habit
  4. Pattern: dummy head (no special case for the first node)
  5. Pattern: reversal (iterative and recursive)
  6. Pattern: fast & slow pointers (middle, cycle detection)
  7. Pattern: two pointers with a gap (n-th node from the end)
  8. Pattern: merging two sorted lists
  9. A doubly linked list from scratch
 10. How to recognize which pattern to use
"""

# =================================================================
# 1. WHAT A LINKED LIST IS
# =================================================================
# Each NODE holds a value and a reference ("pointer") to the next node.
# The nodes can be anywhere in memory; only the pointers connect them.
#
#   head
#    |
#   [1 | *]--> [2 | *]--> [3 | *]--> None
#
#                      array          linked list
#   access i-th        O(1)           O(n)  (walk from head)
#   insert at front    O(n)           O(1)
#   insert after node  O(n)           O(1)  (if you already hold the node)
#   delete after node  O(n)           O(1)
#   extra memory       none           one pointer per node
#
# Linked lists shine when you insert/delete a lot and rarely need index access.
# In interviews they test whether you can move pointers WITHOUT losing nodes.


class ListNode:                    # exactly the LeetCode definition
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


def build(values):
    """[1, 2, 3] -> 1 -> 2 -> 3 -> None (returns the head)."""
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def show(head):
    return " -> ".join(map(str, to_list(head))) + " -> None"


# =================================================================
# 2. A SINGLY LINKED LIST CLASS
# =================================================================
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def push_front(self, val):          # O(1)
        self.head = ListNode(val, self.head)
        self.size += 1

    def append(self, val):              # O(n): must walk to the end
        node = ListNode(val)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node
        self.size += 1

    def get(self, index):               # O(n)
        if not 0 <= index < self.size:
            raise IndexError(index)
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur.val

    def insert(self, index, val):       # O(index)
        if not 0 <= index <= self.size:
            raise IndexError(index)
        if index == 0:
            self.push_front(val)
            return
        prev = self.head
        for _ in range(index - 1):      # stop at the node BEFORE the position
            prev = prev.next
        prev.next = ListNode(val, prev.next)
        self.size += 1

    def remove(self, val):              # O(n): delete the first node with val
        prev, cur = None, self.head
        while cur:
            if cur.val == val:
                if prev is None:
                    self.head = cur.next        # removing the head
                else:
                    prev.next = cur.next        # bypass cur
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def __repr__(self):
        return show(self.head)


print("=== 2. SinglyLinkedList ===")
sll = SinglyLinkedList()
for v in [2, 3]:
    sll.append(v)
sll.push_front(1)
sll.insert(3, 4)
print("list:", sll, "| size:", sll.size, "| get(2):", sll.get(2))
sll.remove(1)
sll.remove(3)
print("after removing 1 and 3:", sll)

# =================================================================
# 3. TRAVERSAL HABITS
# =================================================================
#  - Loop with `while cur:` to visit every node.
#  - Loop with `while cur.next:` to STOP AT THE LAST node (e.g. to append).
#  - Before changing cur.next, SAVE it if you still need the rest of the list.
#  - Draw boxes and arrows on paper. Linked-list bugs are almost always a
#    pointer that was overwritten too early.
print("\n=== 3. Traversal ===")
head = build([5, 1, 4, 2])
length, total, cur = 0, 0, head
while cur:
    length += 1
    total += cur.val
    cur = cur.next
print(show(head), "| length:", length, "| sum:", total)

# =================================================================
# 4. DUMMY HEAD
# =================================================================
# Deleting or inserting at the FRONT normally needs a special case.
# A fake node in front of the head removes it: every real node now has a
# previous node. Return dummy.next at the end.
print("\n=== 4. Dummy head ===")


def remove_all(head, val):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        if prev.next.val == val:
            prev.next = prev.next.next      # skip it; DON'T move prev
        else:
            prev = prev.next
    return dummy.next


print("remove_all(7 -> 7 -> 1 -> 7 -> 2, 7):", show(remove_all(build([7, 7, 1, 7, 2]), 7)))

# =================================================================
# 5. REVERSAL
# =================================================================
#   prev   cur    nxt
#   None   [1] -> [2] -> [3]
# Each step: save nxt, point cur back at prev, move both forward.
print("\n=== 5. Reversal ===")


def reverse(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next      # 1. save
        cur.next = prev     # 2. flip
        prev = cur          # 3. advance prev
        cur = nxt           # 4. advance cur
    return prev


def reverse_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)   # reverse the rest
    head.next.next = head                     # the next node now points back at us
    head.next = None
    return new_head


print("reverse          :", show(reverse(build([1, 2, 3, 4]))))
print("reverse_recursive:", show(reverse_recursive(build([1, 2, 3, 4]))))

# =================================================================
# 6. FAST & SLOW POINTERS
# =================================================================
# slow moves 1 step, fast moves 2 steps.
#  - When fast reaches the end, slow is in the MIDDLE.
#  - If there is a cycle, fast eventually laps slow and they MEET.
print("\n=== 6. Fast & slow ===")


def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:            # 'is' = same node object
            return True
    return False


print("middle of 1..5:", middle(build([1, 2, 3, 4, 5])).val,
      "| middle of 1..6:", middle(build([1, 2, 3, 4, 5, 6])).val)
cyc = build([1, 2, 3, 4])
cyc.next.next.next.next = cyc.next          # 4 -> 2 makes a cycle
print("has_cycle(straight):", has_cycle(build([1, 2, 3])), "| has_cycle(looped):", has_cycle(cyc))

# =================================================================
# 7. TWO POINTERS WITH A GAP
# =================================================================
# To find the n-th node from the END in one pass: move `lead` n steps ahead,
# then move both until lead falls off. The gap stays n.
print("\n=== 7. Gap pointers ===")


def nth_from_end(head, n):
    lead = trail = head
    for _ in range(n):
        lead = lead.next
    while lead:
        lead = lead.next
        trail = trail.next
    return trail.val


print("2nd from end of 1..5:", nth_from_end(build([1, 2, 3, 4, 5]), 2))

# =================================================================
# 8. MERGING TWO SORTED LISTS
# =================================================================
# Same idea as merging arrays, but we RELINK existing nodes: O(1) extra space.
print("\n=== 8. Merge ===")


def merge(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b                     # attach whatever is left
    return dummy.next


print("merge:", show(merge(build([1, 4, 6]), build([2, 3, 7, 8]))))

# =================================================================
# 9. DOUBLY LINKED LIST
# =================================================================
# Each node also points to the PREVIOUS node, so you can delete a node in
# O(1) when you hold it, and walk backwards. Two SENTINEL nodes (head and
# tail) remove every empty-list special case. This exact structure powers the
# LRU cache in 03_advanced/04_lru_cache.
print("\n=== 9. Doubly linked list ===")


class DNode:
    def __init__(self, val=None):
        self.val = val
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = DNode()            # sentinel
        self.tail = DNode()            # sentinel
        self.head.next = self.tail
        self.tail.prev = self.head

    def _insert_between(self, node, left, right):
        node.prev, node.next = left, right
        left.next = node
        right.prev = node

    def push_front(self, val):         # O(1)
        node = DNode(val)
        self._insert_between(node, self.head, self.head.next)
        return node

    def push_back(self, val):          # O(1)
        node = DNode(val)
        self._insert_between(node, self.tail.prev, self.tail)
        return node

    def unlink(self, node):            # O(1) - the reason doubly lists exist
        node.prev.next = node.next
        node.next.prev = node.prev

    def forward(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.val)
            cur = cur.next
        return out

    def backward(self):
        out, cur = [], self.tail.prev
        while cur is not self.head:
            out.append(cur.val)
            cur = cur.prev
        return out


dll = DoublyLinkedList()
dll.push_back(2)
middle_node = dll.push_back(3)
dll.push_back(4)
dll.push_front(1)
print("forward :", dll.forward(), "| backward:", dll.backward())
dll.unlink(middle_node)
print("after unlinking 3:", dll.forward())

# =================================================================
# 10. WHICH PATTERN?
# =================================================================
#   head might change / delete nodes          -> dummy head
#   "reverse", "palindrome list", "reorder"   -> reversal (often of one half)
#   "middle", "cycle", "split in half"        -> fast & slow pointers
#   "k-th from the end", "remove from end"    -> two pointers with a gap
#   "merge", "sort a list"                    -> merge two sorted lists
#   O(1) delete of a known node, LRU          -> doubly linked list + sentinels
print("\nDone. Now open exercises.py!")