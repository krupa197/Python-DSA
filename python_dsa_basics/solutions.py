"""
SOLUTIONS - check these only AFTER trying exercises.py yourself!
================================================================
Run:  python solutions.py      (runs the same tests against these solutions)

Each solution lists its time / space complexity and the key idea.
"""
from collections import Counter
from exercises import ListNode, run_tests  # reuse the same test runner


# 1. Sum of digits - O(number of digits) time, O(1) space
#    n % 10 gives the last digit, n // 10 removes it.
def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# 2. FizzBuzz - O(n)
#    Check the "both" case (divisible by 15) FIRST, otherwise it is never reached.
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


# 3. Find max - O(n)
#    Start from the first element (not 0!) so all-negative lists work.
def find_max(nums):
    if not nums:
        return None
    best = nums[0]
    for x in nums[1:]:
        if x > best:
            best = x
    return best


# 4. Fast power - O(log n) time, O(log n) recursion depth
#    x^n = (x^(n//2))^2        if n is even
#    x^n = (x^(n//2))^2 * x    if n is odd
#    Compute the half ONCE; calling fast_power twice would make it O(n).
def fast_power(x, n):
    if n == 0:
        return 1
    half = fast_power(x, n // 2)
    result = half * half
    if n % 2 == 1:
        result *= x
    return result


# 5. Palindrome with two pointers - O(n) time, O(1) extra space
#    Skip non-alphanumeric characters from both ends, compare lowercase.
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        else:
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
    return True


# 6. Move zeros - O(n) time, O(1) space
#    'write' marks where the next non-zero belongs. Swapping each non-zero
#    into place pushes the zeros toward the end, and the order is preserved.
def move_zeros(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


# 7. Two Sum - O(n) time, O(n) space
#    For each x, ask: have I already seen (target - x)? A dict answers in O(1).
#    Check BEFORE inserting x so an element is not paired with itself.
def two_sum(nums, target):
    seen = {}                      # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


# 8. First unique character - O(n): two passes
#    Pass 1 counts characters, pass 2 finds the first with count 1.
def first_unique_char(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


# 9. Anagram - O(n) with Counter (sorted(a) == sorted(b) also works, O(n log n))
def is_anagram(a, b):
    return len(a) == len(b) and Counter(a) == Counter(b)


# 10. Valid brackets - O(n) time, O(n) space
#     Push openers. On a closer, the top of the stack must be its partner.
#     At the end the stack must be empty (no unclosed openers).
def is_valid_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


# 11. Binary search - O(log n)
#     Invariant: if target exists, it is inside arr[lo..hi].
#     Use 'lo <= hi' (inclusive) and move PAST mid (mid + 1 / mid - 1).
#     Otherwise the loop never ends.
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# 12. Reverse linked list - O(n) time, O(1) space
#     Walk the list, flipping each 'next' pointer to point backwards.
#     Save cur.next BEFORE overwriting it, or you lose the rest of the list.
def reverse_linked_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


if __name__ == "__main__":
    run_tests(globals())