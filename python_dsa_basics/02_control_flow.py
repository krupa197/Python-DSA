"""
LESSON 02 - Control Flow: if / for / while
==========================================
Run:  python 02_control_flow.py

Every algorithm is built from three things:
    sequence (do this, then that), selection (if), repetition (loops).
"""

# ---------------------------------------------------------------
# 1. IF / ELIF / ELSE  - indentation (4 spaces) defines the block
# ---------------------------------------------------------------
print("--- 1. if / elif / else ---")


def classify(n):
    if n < 0:
        return "negative"
    elif n == 0:
        return "zero"
    else:
        return "positive"


for v in [-5, 0, 7]:
    print(v, "->", classify(v))

# One-line conditional expression (ternary)
n = 9
parity = "even" if n % 2 == 0 else "odd"
print(n, "is", parity)

# ---------------------------------------------------------------
# 2. RANGE - the index generator you will use everywhere
# ---------------------------------------------------------------
print("\n--- 2. range ---")
print("range(5)        ->", list(range(5)))          # 0..4
print("range(2, 6)     ->", list(range(2, 6)))       # 2..5 (end excluded!)
print("range(0, 10, 3) ->", list(range(0, 10, 3)))   # step 3
print("range(5, 0, -1) ->", list(range(5, 0, -1)))   # count down 5..1
print("range(4, -1, -1)->", list(range(4, -1, -1)))  # 4..0 (reverse indexes)

# ---------------------------------------------------------------
# 3. FOR LOOPS - over values, indexes, or both
# ---------------------------------------------------------------
print("\n--- 3. for loops ---")
nums = [10, 20, 30]

for x in nums:                    # values
    print("value", x)

for i in range(len(nums)):        # indexes (when you need nums[i+1], swaps...)
    print("index", i, "value", nums[i])

for i, x in enumerate(nums):      # both - the most Pythonic
    print("enumerate:", i, x)

names = ["a", "b", "c"]
for x, ch in zip(nums, names):    # walk two lists together
    print("zip:", x, ch)

# ---------------------------------------------------------------
# 4. NESTED LOOPS - O(n^2) patterns (all pairs)
# ---------------------------------------------------------------
print("\n--- 4. Nested loops: all pairs i < j ---")
arr = [1, 2, 3, 4]
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):   # j starts after i -> each pair once
        print((arr[i], arr[j]), end=" ")
print()

# ---------------------------------------------------------------
# 5. WHILE LOOPS - when you don't know how many steps in advance
# ---------------------------------------------------------------
print("\n--- 5. while loops ---")

# Digit sum: keep chopping the last digit
n = 98765
total = 0
while n > 0:
    total += n % 10
    n //= 10
print("digit sum of 98765 =", total)

# TWO POINTERS - a classic DSA pattern built with while
# Reverse a list in place by swapping the ends and moving inward.
arr = [1, 2, 3, 4, 5]
left, right = 0, len(arr) - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
print("reversed in place:", arr)

# ---------------------------------------------------------------
# 6. BREAK, CONTINUE, and FOR...ELSE
# ---------------------------------------------------------------
print("\n--- 6. break / continue / else ---")

# break: stop the loop early (e.g. found what we searched for)
target = 30
for i, x in enumerate([10, 20, 30, 40]):
    if x == target:
        print("found", target, "at index", i)
        break

# continue: skip the rest of this iteration
odds = []
for x in range(10):
    if x % 2 == 0:
        continue
    odds.append(x)
print("odds:", odds)


# for...else: the else runs ONLY if the loop did NOT break
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:          # only check up to sqrt(n) -> O(sqrt n)
        if n % d == 0:
            return False
        d += 1
    return True


print("primes < 30:", [p for p in range(30) if is_prime(p)])

for x in [4, 6, 8]:
    if x % 2 == 1:
        print("found an odd number")
        break
else:
    print("no odd number in [4, 6, 8] (loop finished without break)")

# ---------------------------------------------------------------
# 7. COMMON LOOP PATTERNS (memorize these shapes)
# ---------------------------------------------------------------
print("\n--- 7. Patterns ---")
data = [4, -2, 7, 1, 7, -5]

# a) running max with index
best, best_i = float("-inf"), -1
for i, x in enumerate(data):
    if x > best:
        best, best_i = x, i
print("max", best, "at index", best_i)

# b) counting with a condition
print("negatives:", sum(1 for x in data if x < 0))

# c) prefix sums: prefix[i] = sum of data[0..i-1]
prefix = [0]
for x in data:
    prefix.append(prefix[-1] + x)
print("prefix sums:", prefix)
# sum of data[l..r] (inclusive) in O(1):  prefix[r+1] - prefix[l]
l, r = 1, 3
print(f"sum of data[{l}..{r}] =", prefix[r + 1] - prefix[l])

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Print FizzBuzz for 1..20 (Fizz for %3, Buzz for %5, FizzBuzz for both).
# 2. Use two pointers to check if "racecar" is a palindrome.
# 3. Using nested loops, count pairs (i < j) in [1,5,3,3,2] whose sum is 6.