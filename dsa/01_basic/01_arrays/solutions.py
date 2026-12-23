"""
ARRAYS - SOLUTIONS (look only after trying exercises.py!)
=========================================================
Run:  python solutions.py     (runs the same grader against these solutions)
"""
from exercises import run_tests


# 1. Second largest distinct - O(n) time, O(1) space
#    Keep the top two. A new maximum pushes the old one down to second.
#    'x != first' skips duplicates of the maximum, so [5, 5] gives None.
def second_largest(nums):
    first = second = None
    for x in nums:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    return second


# 2. Reverse in place - O(n) time, O(1) space
#    Swap the two ends, move both pointers inward, stop when they meet.
def reverse_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums


# 3. Merge two sorted lists - O(n + m)
#    One pointer per list. Always take the smaller front element.
#    When one list runs out, copy the rest of the other.
def merge_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:          # '<=' keeps the merge stable
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out


# 4. Two sum on a sorted array - O(n) time, O(1) space
#    Sum too small -> only moving 'left' right can increase it.
#    Sum too big   -> only moving 'right' left can decrease it.
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1
        else:
            right -= 1
    return []


# 5. Remove element - O(n) time, O(1) space
#    'write' = where the next kept value goes. Copy every value != val there.
def remove_element(nums, val):
    write = 0
    for read in range(len(nums)):
        if nums[read] != val:
            nums[write] = nums[read]
            write += 1
    return write


# 6. Container with most water - O(n)
#    The area is limited by the SHORTER wall. Moving the taller wall inward
#    makes the width smaller and can't raise the limit, so move the shorter one.
def max_water(heights):
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        area = (right - left) * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


# 7. Maximum average of length-k window - O(n)
#    Max average = max sum / k. Slide: add the new element, drop the old one.
def max_average(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best / k


# 8. Longest ones with at most k flips - O(n)
#    Rephrase: longest window containing at most k zeros.
#    Expand with 'right'; while there are too many zeros, shrink from 'left'.
def longest_ones(nums, k):
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# 9. Range sums - O(n + q)
#    prefix[i] = sum of the first i elements, so sum(l..r) = prefix[r+1] - prefix[l].
def range_sums(nums, queries):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return [prefix[r + 1] - prefix[l] for l, r in queries]


# 10. Count subarrays with sum k - O(n) time, O(n) space
#     A subarray ending here sums to k exactly when some EARLIER prefix
#     equals (running - k). Count how often each prefix has appeared.
#     seen starts with {0: 1}: the empty prefix, for subarrays starting at index 0.
def subarray_sum_k(nums, k):
    seen = {0: 1}
    running = count = 0
    for x in nums:
        running += x
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count


# 11. Kadane - O(n), O(1) space
#     best subarray ENDING at i = max(nums[i], best ending at i-1 + nums[i]).
#     Start from nums[0] (not 0) so an all-negative array returns its largest value.
def max_subarray_sum(nums):
    current = best = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


# 12. Product except self - O(n), O(1) extra space besides the output
#     Pass 1 (left to right):  out[i] = product of everything LEFT of i.
#     Pass 2 (right to left):  multiply in the product of everything RIGHT of i.
def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out


# 13. Rotate right by k - O(n) time, O(1) space
#     Reverse all, then reverse the first k, then reverse the rest.
#     k %= n handles k >= n. Check for empty first to avoid dividing by zero.
def rotate_right(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k %= n

    def rev(i, j):
        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i, j = i + 1, j - 1

    rev(0, n - 1)
    rev(0, k - 1)
    rev(k, n - 1)
    return nums


if __name__ == "__main__":
    run_tests(globals())