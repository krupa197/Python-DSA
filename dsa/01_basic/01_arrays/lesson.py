"""
DSA LEVEL 1 - TOPIC 1: ARRAYS
=============================
Run:  python lesson.py

Contents
  1. What an array is (memory model)
  2. Build a dynamic array from scratch (how Python's list works)
  3. Cost of every operation
  4. Traversal patterns
  5. Pattern: two pointers (opposite ends)
  6. Pattern: two pointers (same direction / read-write)
  7. Pattern: sliding window (fixed size)
  8. Pattern: sliding window (variable size)
  9. Pattern: prefix sums (+ hash map)
 10. Pattern: Kadane's algorithm (maximum subarray)
 11. In-place tricks: rotate by reversal, Dutch national flag
 12. How to recognize which pattern to use
"""

# =================================================================
# 1. WHAT AN ARRAY IS
# =================================================================
# An array stores elements in ONE CONTIGUOUS block of memory:
#
#   index:    0     1     2     3     4
#           +-----+-----+-----+-----+-----+
#   memory: | 10  | 20  | 30  | 40  | 50  |
#           +-----+-----+-----+-----+-----+
#   address: 1000  1008  1016  1024  1032     (8 bytes per slot)
#
# address_of(i) = start + i * slot_size  -> one multiplication + addition.
# That is why reading arr[i] is O(1), no matter how big the array is.
#
# The downside: to insert in the MIDDLE, everything after it must shift
# right by one slot -> O(n). Same for deleting from the middle.
#
# A STATIC array has a fixed size (C, Java int[]).
# A DYNAMIC array (Python list, Java ArrayList, C++ vector) grows itself.

print("=== 1. Arrays: O(1) indexing ===")
arr = [10, 20, 30, 40, 50]
print("arr[3] =", arr[3], "(found directly, no searching)")


# =================================================================
# 2. A DYNAMIC ARRAY FROM SCRATCH
# =================================================================
# Idea: keep a fixed-size block with spare room (capacity).
# When it is full, allocate a block TWICE as big and copy everything.
# Copying is O(n), but it happens so rarely that append is O(1) on
# average ("amortized O(1)"): 1 + 2 + 4 + ... + n < 2n copies in total.

class DynamicArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity   # pretend this is raw fixed memory
        self.copies = 0                        # for the demo: elements copied

    def __len__(self):
        return self._size

    def _check(self, i):
        if not 0 <= i < self._size:
            raise IndexError(f"index {i} out of range for size {self._size}")

    def __getitem__(self, i):                  # O(1)
        self._check(i)
        return self._data[i]

    def __setitem__(self, i, value):           # O(1)
        self._check(i)
        self._data[i] = value

    def _resize(self, new_capacity):           # O(n)
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value):                   # amortized O(1)
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = value
        self._size += 1

    def insert(self, i, value):                # O(n): shift right
        if not 0 <= i <= self._size:
            raise IndexError("insert index out of range")
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        for j in range(self._size, i, -1):     # walk from the end backwards
            self._data[j] = self._data[j - 1]
        self._data[i] = value
        self._size += 1

    def pop(self, i=None):                     # O(1) at end, O(n) elsewhere
        if self._size == 0:
            raise IndexError("pop from empty array")
        if i is None:
            i = self._size - 1
        self._check(i)
        value = self._data[i]
        for j in range(i, self._size - 1):     # shift left to close the gap
            self._data[j] = self._data[j + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return value

    def __repr__(self):
        items = ", ".join(str(self._data[i]) for i in range(self._size))
        return f"DynamicArray([{items}], size={self._size}, capacity={self._capacity})"


print("\n=== 2. DynamicArray from scratch ===")
da = DynamicArray()
for x in range(1, 6):
    da.append(x)
    print("append", x, "->", da)
da.insert(0, 99)
print("insert(0, 99) ->", da)
print("pop(0) ->", da.pop(0), "|", da)
print("pop()  ->", da.pop(), "|", da)

big = DynamicArray()
n = 100_000
for x in range(n):
    big.append(x)
print(f"{n} appends caused {big.copies} element copies "
      f"= {big.copies / n:.2f} copies per append -> amortized O(1)")


# =================================================================
# 3. COST OF OPERATIONS (Python list)
# =================================================================
#   arr[i], arr[i] = x          O(1)
#   append(x), pop()            O(1) amortized
#   insert(i, x), pop(i)        O(n - i)  -> front is the worst
#   x in arr, arr.index(x)      O(n)      (linear search)
#   arr[a:b] (slice copy)       O(b - a)
#   arr.sort(), sorted(arr)     O(n log n)
#   len(arr)                    O(1)
#   min / max / sum             O(n)


# =================================================================
# 4. TRAVERSAL PATTERNS
# =================================================================
print("\n=== 4. Traversal ===")
nums = [4, 7, 1, 9, 3]
print("forward :", [nums[i] for i in range(len(nums))])
print("backward:", [nums[i] for i in range(len(nums) - 1, -1, -1)])
print("adjacent pairs:", [(nums[i], nums[i + 1]) for i in range(len(nums) - 1)])

# Linear search - O(n)
def linear_search(arr, target):
    for i, x in enumerate(arr):
        if x == target:
            return i
    return -1

print("linear_search(9) =", linear_search(nums, 9))

# Single pass that tracks state: largest and second largest
first = second = float("-inf")
for x in nums:
    if x > first:
        first, second = x, first
    elif first > x > second:
        second = x
print("largest =", first, "| second largest =", second)


# =================================================================
# 5. TWO POINTERS - OPPOSITE ENDS
# =================================================================
# Put one pointer at each end and move them toward each other.
# Works on SORTED arrays (pair sums) or symmetric problems (reverse, palindrome).
# Turns many O(n^2) "check all pairs" problems into O(n).
print("\n=== 5. Two pointers (opposite ends) ===")

def pair_with_sum(sorted_arr, target):
    left, right = 0, len(sorted_arr) - 1
    while left < right:
        s = sorted_arr[left] + sorted_arr[right]
        if s == target:
            return left, right
        if s < target:
            left += 1          # need a bigger sum -> move the small end up
        else:
            right -= 1         # need a smaller sum -> move the big end down
    return None

print("pair summing to 14 in [1,3,4,6,8,11]:", pair_with_sum([1, 3, 4, 6, 8, 11], 14))

# Container with most water: area = width * shorter height.
# Always move the SHORTER wall: moving the taller one can never help.
def max_water(heights):
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best

print("max water [1,8,6,2,5,4,8,3,7]:", max_water([1, 8, 6, 2, 5, 4, 8, 3, 7]))


# =================================================================
# 6. TWO POINTERS - SAME DIRECTION (read / write)
# =================================================================
# 'read' scans every element; 'write' marks where the next KEPT element goes.
# Lets you filter an array IN PLACE with O(1) extra space.
print("\n=== 6. Two pointers (read / write) ===")

def remove_duplicates_sorted(arr):
    if not arr:
        return 0
    write = 1
    for read in range(1, len(arr)):
        if arr[read] != arr[write - 1]:     # a new value -> keep it
            arr[write] = arr[read]
            write += 1
    return write                            # arr[:write] holds the unique values

data = [1, 1, 2, 3, 3, 3, 4]
k = remove_duplicates_sorted(data)
print("unique count:", k, "| unique part:", data[:k])


# =================================================================
# 7. SLIDING WINDOW - FIXED SIZE
# =================================================================
# "Something about every subarray of length k."
# Don't recompute each window from scratch (O(n*k)).
# Slide: add the element entering, subtract the one leaving -> O(n).
#
#   [2 1 5] 1 3 2      sum = 8
#    2 [1 5 1] 3 2     sum = 8 - 2 + 1 = 7
#    2 1 [5 1 3] 2     sum = 7 - 1 + 3 = 9
print("\n=== 7. Sliding window (fixed) ===")

def max_sum_window(arr, k):
    window = sum(arr[:k])
    best = window
    for i in range(k, len(arr)):
        window += arr[i] - arr[i - k]       # enter arr[i], leave arr[i-k]
        best = max(best, window)
    return best

print("max sum of 3 consecutive in [2,1,5,1,3,2]:", max_sum_window([2, 1, 5, 1, 3, 2], 3))


# =================================================================
# 8. SLIDING WINDOW - VARIABLE SIZE
# =================================================================
# Grow the window with 'right'. While the window breaks the rule,
# shrink it from 'left'. Each element enters and leaves once -> O(n).
print("\n=== 8. Sliding window (variable) ===")

def longest_subarray_sum_at_most(arr, limit):
    """Longest subarray of NON-NEGATIVE numbers with sum <= limit."""
    left = total = best = 0
    for right, x in enumerate(arr):
        total += x                          # expand
        while total > limit:                # invalid -> shrink
            total -= arr[left]
            left += 1
        best = max(best, right - left + 1)  # window [left..right] is valid
    return best

print("longest with sum <= 5 in [1,2,1,0,1,1,0,4]:",
      longest_subarray_sum_at_most([1, 2, 1, 0, 1, 1, 0, 4], 5))
# NOTE: this only works when all numbers are >= 0 (adding never lowers the sum).
# With negative numbers, use prefix sums instead (section 9).


# =================================================================
# 9. PREFIX SUMS
# =================================================================
# prefix[i] = arr[0] + ... + arr[i-1]   (prefix[0] = 0)
# sum(arr[l..r]) = prefix[r+1] - prefix[l]  -> O(1) per query after O(n) setup.
print("\n=== 9. Prefix sums ===")
arr = [3, -1, 4, 1, 5, -9, 2]
prefix = [0]
for x in arr:
    prefix.append(prefix[-1] + x)
print("arr   :", arr)
print("prefix:", prefix)
for l, r in [(0, 2), (2, 5), (1, 6)]:
    print(f"  sum(arr[{l}..{r}]) = {prefix[r + 1] - prefix[l]}  (check: {sum(arr[l:r + 1])})")

# Prefix sums + hash map: count subarrays with sum exactly k (negatives allowed).
# A subarray (j..i] sums to k  <=>  prefix_i - prefix_j == k  <=>  prefix_j == prefix_i - k
def count_subarrays_with_sum(arr, k):
    seen = {0: 1}             # prefix value -> how many times it has occurred
    running = count = 0
    for x in arr:
        running += x
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count

print("subarrays of [1,2,3,-2,2] summing to 3:", count_subarrays_with_sum([1, 2, 3, -2, 2], 3))


# =================================================================
# 10. KADANE'S ALGORITHM - MAXIMUM SUBARRAY SUM
# =================================================================
# At each index decide: extend the previous subarray, or start fresh here?
# If the running sum so far is negative, it can only hurt -> start fresh.
print("\n=== 10. Kadane ===")

def max_subarray(arr):
    current = best = arr[0]
    start = best_start = best_end = 0
    for i in range(1, len(arr)):
        if current < 0:
            current, start = arr[i], i      # start fresh
        else:
            current += arr[i]               # extend
        if current > best:
            best, best_start, best_end = current, start, i
    return best, arr[best_start:best_end + 1]

print("max subarray of [-2,1,-3,4,-1,2,1,-5,4]:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))


# =================================================================
# 11. IN-PLACE TRICKS
# =================================================================
print("\n=== 11. In-place tricks ===")

def reverse_range(arr, i, j):
    while i < j:
        arr[i], arr[j] = arr[j], arr[i]
        i, j = i + 1, j - 1

# Rotate right by k with O(1) extra space: reverse all, then each part.
#   [1 2 3 4 5], k=2 -> reverse all [5 4 3 2 1]
#   -> reverse first k [4 5 | 3 2 1] -> reverse rest [4 5 | 1 2 3]
def rotate_right(arr, k):
    n = len(arr)
    if n == 0:
        return arr
    k %= n                    # rotating by n changes nothing
    reverse_range(arr, 0, n - 1)
    reverse_range(arr, 0, k - 1)
    reverse_range(arr, k, n - 1)
    return arr

print("rotate [1,2,3,4,5] right by 2:", rotate_right([1, 2, 3, 4, 5], 2))

# Dutch national flag: sort 0s, 1s, 2s in ONE pass.
#   [0 .. low-1] = 0s | [low .. mid-1] = 1s | [mid .. high] = unknown | [high+1 ..] = 2s
def sort_012(arr):
    low, mid, high = 0, 0, len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1         # don't move mid: the swapped-in value is unchecked
    return arr

print("sort_012 [2,0,2,1,1,0]:", sort_012([2, 0, 2, 1, 1, 0]))


# =================================================================
# 12. WHICH PATTERN?
# =================================================================
#   "sorted array" + "pair / triplet"          -> two pointers (opposite)
#   "in place", "remove", "without extra space"-> read/write pointers
#   "subarray of length k"                     -> fixed sliding window
#   "longest/shortest subarray such that..."   -> variable sliding window
#     (only if all values >= 0; else prefix sums)
#   "sum of range", many queries               -> prefix sums
#   "count subarrays with sum k"               -> prefix sums + dict
#   "maximum subarray sum"                     -> Kadane
#   "each element vs everything left/right"    -> prefix & suffix arrays
print("\nDone. Now open exercises.py!")