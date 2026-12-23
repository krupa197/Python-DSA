"""
ARRAYS - EXERCISES
==================
Run:  python exercises.py

Replace each `raise NotImplementedError` with your solution and run the file.
Each problem names the pattern from lesson.py it practises.
Target complexity is given. A brute force that passes is a good first step,
but then try to reach the target.
"""


# ---------------------------------------------------------------
# 1. [Traversal]  Second largest DISTINCT value, or None if it doesn't exist.
#    second_largest([4, 7, 1, 9, 3]) -> 7      second_largest([5, 5]) -> None
#    Target: O(n) time, one pass, no sorting.
# ---------------------------------------------------------------
def second_largest(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 2. [Two pointers - opposite]  Reverse the list IN PLACE and return it.
#    reverse_in_place([1, 2, 3, 4]) -> [4, 3, 2, 1]
#    Target: O(n) time, O(1) extra space. No slicing, no .reverse().
# ---------------------------------------------------------------
def reverse_in_place(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 3. [Two pointers - same direction]  Merge two SORTED lists into a new
#    sorted list.
#    merge_sorted([1, 3, 5], [2, 4, 6, 8]) -> [1, 2, 3, 4, 5, 6, 8]
#    Target: O(n + m). Don't use sorted().
# ---------------------------------------------------------------
def merge_sorted(a, b):
    raise NotImplementedError


# ---------------------------------------------------------------
# 4. [Two pointers - opposite]  nums is SORTED. Return [i, j] (i < j) with
#    nums[i] + nums[j] == target, or [] if there is no such pair.
#    two_sum_sorted([2, 7, 11, 15], 9) -> [0, 1]
#    Target: O(n) time, O(1) space (no dict!).
# ---------------------------------------------------------------
def two_sum_sorted(nums, target):
    raise NotImplementedError


# ---------------------------------------------------------------
# 5. [Read / write pointers]  Remove every occurrence of val IN PLACE.
#    Return k = number of remaining elements. nums[:k] must hold them
#    (any order).
#    remove_element([3, 2, 2, 3], 3) -> 2, and nums[:2] == [2, 2]
#    Target: O(n) time, O(1) space.
# ---------------------------------------------------------------
def remove_element(nums, val):
    raise NotImplementedError


# ---------------------------------------------------------------
# 6. [Two pointers - opposite]  Container with most water.
#    heights[i] is a vertical line at x = i. Pick two lines that, with the
#    x-axis, hold the most water: (j - i) * min(heights[i], heights[j]).
#    max_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) -> 49
#    Target: O(n).
# ---------------------------------------------------------------
def max_water(heights):
    raise NotImplementedError


# ---------------------------------------------------------------
# 7. [Sliding window - fixed]  Maximum AVERAGE of any subarray of length k.
#    max_average([1, 12, -5, -6, 50, 3], 4) -> 12.75
#    Target: O(n).
# ---------------------------------------------------------------
def max_average(nums, k):
    raise NotImplementedError


# ---------------------------------------------------------------
# 8. [Sliding window - variable]  nums contains only 0s and 1s.
#    You may flip at most k zeros into ones. Return the length of the
#    longest run of consecutive 1s you can get.
#    longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2) -> 6
#    Hint: longest window containing at most k zeros.
#    Target: O(n).
# ---------------------------------------------------------------
def longest_ones(nums, k):
    raise NotImplementedError


# ---------------------------------------------------------------
# 9. [Prefix sums]  Answer many range-sum queries. Each query (l, r) asks
#    for nums[l] + ... + nums[r] (inclusive). Return a list of answers.
#    range_sums([-2, 0, 3, -5, 2, -1], [(0, 2), (2, 5), (0, 5)]) -> [1, -1, -3]
#    Target: O(n + q), i.e. O(1) per query after building prefix sums.
# ---------------------------------------------------------------
def range_sums(nums, queries):
    raise NotImplementedError


# ---------------------------------------------------------------
# 10. [Prefix sums + dict]  Count the contiguous subarrays whose sum is k.
#     Numbers can be negative, so the sliding window does NOT work here.
#     subarray_sum_k([1, 1, 1], 2) -> 2
#     Target: O(n).
# ---------------------------------------------------------------
def subarray_sum_k(nums, k):
    raise NotImplementedError


# ---------------------------------------------------------------
# 11. [Kadane]  Largest sum of a non-empty contiguous subarray.
#     max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6   ([4, -1, 2, 1])
#     Target: O(n), O(1) space.
# ---------------------------------------------------------------
def max_subarray_sum(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 12. [Prefix & suffix products]  out[i] = product of every element
#     EXCEPT nums[i]. Do NOT use division (it breaks when there is a 0).
#     product_except_self([1, 2, 3, 4]) -> [24, 12, 8, 6]
#     Target: O(n).
# ---------------------------------------------------------------
def product_except_self(nums):
    raise NotImplementedError


# ---------------------------------------------------------------
# 13. [In-place reversal trick]  Rotate right by k steps IN PLACE, return nums.
#     k can be larger than len(nums).
#     rotate_right([1, 2, 3, 4, 5, 6, 7], 3) -> [5, 6, 7, 1, 2, 3, 4]
#     Target: O(n) time, O(1) extra space (no slicing).
# ---------------------------------------------------------------
def rotate_right(nums, k):
    raise NotImplementedError


# ===============================================================
# TEST RUNNER - you don't need to change anything below
# ===============================================================
def _remove_check(f, nums, val):
    k = f(nums, val)
    return k, sorted(nums[:k])


TESTS = {
    "second_largest": [
        ("[4,7,1,9,3]", lambda f: f([4, 7, 1, 9, 3]), 7),
        ("[5,5]", lambda f: f([5, 5]), None),
        ("[1]", lambda f: f([1]), None),
        ("[-1,-2]", lambda f: f([-1, -2]), -2),
        ("[9,9,8]", lambda f: f([9, 9, 8]), 8),
    ],
    "reverse_in_place": [
        ("[1,2,3,4]", lambda f: f([1, 2, 3, 4]), [4, 3, 2, 1]),
        ("[1,2,3]", lambda f: f([1, 2, 3]), [3, 2, 1]),
        ("[]", lambda f: f([]), []),
    ],
    "merge_sorted": [
        ("[1,3,5],[2,4,6,8]", lambda f: f([1, 3, 5], [2, 4, 6, 8]), [1, 2, 3, 4, 5, 6, 8]),
        ("[],[1]", lambda f: f([], [1]), [1]),
        ("[1,1],[1]", lambda f: f([1, 1], [1]), [1, 1, 1]),
    ],
    "two_sum_sorted": [
        ("[2,7,11,15], 9", lambda f: f([2, 7, 11, 15], 9), [0, 1]),
        ("[1,3,4,6,8,11], 10", lambda f: f([1, 3, 4, 6, 8, 11], 10), [2, 3]),
        ("[1,2], 4", lambda f: f([1, 2], 4), []),
    ],
    "remove_element": [
        ("[3,2,2,3], 3", lambda f: _remove_check(f, [3, 2, 2, 3], 3), (2, [2, 2])),
        ("[0,1,2,2,3,0,4,2], 2", lambda f: _remove_check(f, [0, 1, 2, 2, 3, 0, 4, 2], 2),
         (5, [0, 0, 1, 3, 4])),
        ("[1], 1", lambda f: _remove_check(f, [1], 1), (0, [])),
    ],
    "max_water": [
        ("[1,8,6,2,5,4,8,3,7]", lambda f: f([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49),
        ("[1,1]", lambda f: f([1, 1]), 1),
        ("[4,3,2,1,4]", lambda f: f([4, 3, 2, 1, 4]), 16),
    ],
    "max_average": [
        ("[1,12,-5,-6,50,3], 4", lambda f: f([1, 12, -5, -6, 50, 3], 4), 12.75),
        ("[5], 1", lambda f: f([5], 1), 5.0),
        ("[-1,-2,-3], 2", lambda f: f([-1, -2, -3], 2), -1.5),
    ],
    "longest_ones": [
        ("[1,1,1,0,0,0,1,1,1,1,0], 2", lambda f: f([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2), 6),
        ("long case, k=3",
         lambda f: f([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3), 10),
        ("[0,0], 0", lambda f: f([0, 0], 0), 0),
    ],
    "range_sums": [
        ("[-2,0,3,-5,2,-1]", lambda f: f([-2, 0, 3, -5, 2, -1], [(0, 2), (2, 5), (0, 5)]),
         [1, -1, -3]),
        ("single element", lambda f: f([7], [(0, 0)]), [7]),
    ],
    "subarray_sum_k": [
        ("[1,1,1], 2", lambda f: f([1, 1, 1], 2), 2),
        ("[1,2,3], 3", lambda f: f([1, 2, 3], 3), 2),
        ("[1,-1,0], 0", lambda f: f([1, -1, 0], 0), 3),
    ],
    "max_subarray_sum": [
        ("[-2,1,-3,4,-1,2,1,-5,4]", lambda f: f([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6),
        ("[-3,-1,-2]", lambda f: f([-3, -1, -2]), -1),
        ("[5,4,-1,7,8]", lambda f: f([5, 4, -1, 7, 8]), 23),
    ],
    "product_except_self": [
        ("[1,2,3,4]", lambda f: f([1, 2, 3, 4]), [24, 12, 8, 6]),
        ("[-1,1,0,-3,3]", lambda f: f([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0]),
    ],
    "rotate_right": [
        ("[1..7], 3", lambda f: f([1, 2, 3, 4, 5, 6, 7], 3), [5, 6, 7, 1, 2, 3, 4]),
        ("[-1,-100,3,99], 2", lambda f: f([-1, -100, 3, 99], 2), [3, 99, -1, -100]),
        ("[1,2], 5", lambda f: f([1, 2], 5), [2, 1]),
        ("[], 3", lambda f: f([], 3), []),
    ],
}


def run_tests(namespace):
    passed_ex = todo_ex = 0
    for i, (name, cases) in enumerate(TESTS.items(), 1):
        fn = namespace[name]
        failures = []
        todo = False
        for desc, call, expected in cases:
            try:
                got = call(fn)
            except NotImplementedError:
                todo = True
                break
            except Exception as e:  # show the error instead of crashing
                failures.append(f"{name}({desc}) raised {type(e).__name__}: {e}")
                continue
            if got != expected:
                failures.append(f"{name}({desc}) returned {got!r}, expected {expected!r}")
        if todo:
            todo_ex += 1
            print(f"[TODO] {i:>2}. {name}")
        elif failures:
            print(f"[FAIL] {i:>2}. {name}")
            for msg in failures:
                print("         ", msg)
        else:
            passed_ex += 1
            print(f"[PASS] {i:>2}. {name}")
    print(f"\n{passed_ex}/{len(TESTS)} exercises passed, {todo_ex} still TODO.")


if __name__ == "__main__":
    run_tests(globals())