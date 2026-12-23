"""
LINKED LISTS - SOLUTIONS (look only after trying exercises.py!)
===============================================================
Run:  python solutions.py     (runs the same tests against these solutions)
"""
from exercises import TESTS, ListNode   # same tests and node class
from grader import run_tests            # importing exercises put dsa/ on sys.path


# ---------------- WARM-UP ----------------

# 1. Length - O(n).
def list_length(head):
    count = 0
    while head:
        count += 1
        head = head.next
    return count


# 2. k-th value - O(k). Stop early if the list runs out.
def get_kth(head, k):
    cur = head
    for _ in range(k):
        if cur is None:
            return -1
        cur = cur.next
    return cur.val if cur else -1


# 3. Delete all occurrences - O(n).
#    The dummy node means the head is deleted like any other node.
#    After deleting, DON'T advance prev: the new prev.next must be checked too.
def delete_value(head, val):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        if prev.next.val == val:
            prev.next = prev.next.next
        else:
            prev = prev.next
    return dummy.next


# ---------------- CORE ----------------

# 4. Reverse - O(n) time, O(1) space. Save, flip, advance, advance.
def reverse_list(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# 5. Middle - O(n). When fast can't take two more steps, slow is the middle.
#    Starting both at head gives the SECOND middle for even lengths.
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# 6. Merge - O(n + m) time, O(1) extra space: we relink, we don't copy.
def merge_two(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


# 7. Remove n-th from end - one pass.
#    lead starts n+1 steps ahead of trail (both from dummy), so when lead
#    falls off the end, trail sits just BEFORE the node to delete.
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    lead = trail = dummy
    for _ in range(n + 1):
        lead = lead.next
    while lead:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next
    return dummy.next


# 8. Cycle detection (Floyd) - O(n) time, O(1) space.
#    Inside a cycle the gap between fast and slow shrinks by 1 each step,
#    so they must meet.
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# ---------------- CHALLENGE ----------------

# 9. Palindrome list - O(n) time, O(1) space.
#    Reverse the second half and compare it with the first half.
#    For odd length the middle node ends up in the second half; that's fine,
#    because the loop stops when the (shorter or equal) second half runs out.
def is_palindrome_list(head):
    second = reverse_list(middle_node(head))
    first = head
    while second:
        if first.val != second.val:
            return False
        first, second = first.next, second.next
    return True


# 10. Reorder - O(n) time, O(1) space. Three known patterns combined:
#     1) find the middle   2) reverse the second half   3) weave them.
def reorder_list(head):
    if head is None or head.next is None:
        return
    # 1. middle: slow ends at the end of the first half
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    # 2. cut and reverse the second half
    second = reverse_list(slow.next)
    slow.next = None
    # 3. weave: first1 -> second1 -> first2 -> second2 ...
    first = head
    while second:
        f_next, s_next = first.next, second.next
        first.next = second
        second.next = f_next
        first, second = f_next, s_next


# 11. Add two numbers - O(max(n, m)). Exactly like adding on paper.
#     The loop continues while there is a carry, for the final extra digit.
def add_two_numbers(a, b):
    dummy = tail = ListNode()
    carry = 0
    while a or b or carry:
        total = carry + (a.val if a else 0) + (b.val if b else 0)
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next


# 12. Reverse in k-groups - O(n) time, O(1) space.
#     For each group: check k nodes exist, reverse exactly k nodes, reconnect.
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        # find the k-th node of this group
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next          # fewer than k left: leave them
        group_next = kth.next
        # reverse the group; start prev at group_next so the tail links onward
        prev, cur = group_next, group_prev.next
        while cur is not group_next:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        old_first = group_prev.next        # becomes the group's last node
        group_prev.next = kth              # kth is the new group head
        group_prev = old_first


if __name__ == "__main__":
    run_tests(TESTS, globals())