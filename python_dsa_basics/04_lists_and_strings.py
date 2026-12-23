"""
LESSON 04 - Lists and Strings
=============================
Run:  python 04_lists_and_strings.py

A Python list is a DYNAMIC ARRAY: items stored in order, accessed by index
in O(1). It is the most-used data structure in DSA problems.
A string is an IMMUTABLE sequence of characters (you cannot change it in place).
"""

# ---------------------------------------------------------------
# 1. CREATING AND INDEXING LISTS
# ---------------------------------------------------------------
print("--- 1. Indexing ---")
nums = [10, 20, 30, 40, 50]
print("nums      =", nums)
print("len       =", len(nums))
print("nums[0]   =", nums[0])      # first
print("nums[-1]  =", nums[-1])     # last  (negative index counts from the end)
print("nums[-2]  =", nums[-2])     # second to last
nums[1] = 99                       # lists are MUTABLE
print("after nums[1] = 99:", nums)

# Accessing nums[5] raises IndexError: valid indexes are 0 .. len-1
try:
    nums[5]
except IndexError:
    print("nums[5] -> IndexError (valid indexes are 0..4)")

# ---------------------------------------------------------------
# 2. SLICING  list[start:stop:step]  (stop is EXCLUDED)
# ---------------------------------------------------------------
print("\n--- 2. Slicing ---")
a = [0, 1, 2, 3, 4, 5, 6, 7]
print("a[2:5]   =", a[2:5])     # [2, 3, 4]
print("a[:3]    =", a[:3])      # first 3
print("a[5:]    =", a[5:])      # from index 5 to end
print("a[-3:]   =", a[-3:])     # last 3
print("a[::2]   =", a[::2])     # every 2nd element
print("a[::-1]  =", a[::-1])    # REVERSED copy (very common!)
print("a[:]     =", a[:])       # full shallow copy
# A slice creates a NEW list -> costs O(k) time and memory for k elements.
# Out-of-range slices do NOT error: a[100:] == []
print("a[100:]  =", a[100:])

# ---------------------------------------------------------------
# 3. LIST OPERATIONS AND THEIR COST (Big-O)
# ---------------------------------------------------------------
print("\n--- 3. Operations ---")
arr = [3, 1, 4]
arr.append(1)          # O(1)  add to end           -> [3, 1, 4, 1]
arr.extend([5, 9])     # O(k)  add many to end      -> [3, 1, 4, 1, 5, 9]
print("append/extend:", arr)
last = arr.pop()       # O(1)  remove from end
print("pop() ->", last, arr)
arr.insert(0, 7)       # O(n)  insert at front - shifts every element!
print("insert(0, 7):", arr)
first = arr.pop(0)     # O(n)  remove from front - shifts everything!
print("pop(0) ->", first, arr)
arr.remove(1)          # O(n)  remove FIRST occurrence of value 1
print("remove(1):", arr)
print("4 in arr:", 4 in arr)               # O(n)  linear search
print("arr.index(4):", arr.index(4))       # O(n)  first index of value
print("arr.count(1):", arr.count(1))       # O(n)
print("min/max/sum:", min(arr), max(arr), sum(arr))  # O(n) each

# Sorting
b = [5, 2, 8, 1]
b.sort()                       # in place, O(n log n), returns None!
print("b.sort():", b)
c = sorted([5, 2, 8, 1], reverse=True)   # returns a NEW sorted list
print("sorted(..., reverse=True):", c)
b.reverse()                    # in place reverse, O(n)
print("b.reverse():", b)

# Rule of thumb: work at the END of a list (append/pop) = fast.
# Work at the FRONT (insert(0)/pop(0)) = slow. Use deque for that (Lesson 06).

# ---------------------------------------------------------------
# 4. LIST COMPREHENSIONS - build lists in one line
# ---------------------------------------------------------------
print("\n--- 4. Comprehensions ---")
squares = [x * x for x in range(6)]
evens = [x for x in range(10) if x % 2 == 0]
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]
print("squares:", squares)
print("evens  :", evens)
print("labels :", labels)
# Equivalent loop for squares:
#   squares = []
#   for x in range(6):
#       squares.append(x * x)

# ---------------------------------------------------------------
# 5. 2D LISTS (GRIDS / MATRICES) - and the #1 beginner bug
# ---------------------------------------------------------------
print("\n--- 5. 2D grids ---")
rows, cols = 3, 4
grid = [[0] * cols for _ in range(rows)]   # CORRECT: each row is a new list
grid[0][1] = 5
print("correct grid:", grid)

bad = [[0] * cols] * rows                  # WRONG: 3 references to ONE row
bad[0][1] = 5
print("buggy grid  :", bad, "<- every row changed!")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
print("rows =", len(matrix), "cols =", len(matrix[0]))
for r in range(len(matrix)):
    for c in range(len(matrix[0])):
        print(matrix[r][c], end=" ")
    print()

# Neighbors in a grid (used in BFS/DFS on grids: islands, mazes, ...)
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
r, c = 0, 0
neighbors = []
for dr, dc in DIRS:
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(matrix) and 0 <= nc < len(matrix[0]):   # bounds check
        neighbors.append((nr, nc))
print("neighbors of (0,0):", neighbors)

# Transpose using zip
print("transpose:", [list(col) for col in zip(*matrix)])

# ---------------------------------------------------------------
# 6. REFERENCES vs COPIES
# ---------------------------------------------------------------
print("\n--- 6. Aliasing ---")
x = [1, 2, 3]
y = x               # y is the SAME list (just another name)
y.append(4)
print("x after y.append(4):", x)
z = x[:]            # or list(x) or x.copy() -> a new list
z.append(5)
print("x after z.append(5):", x, "| z:", z)
# For nested lists use copy.deepcopy, or [row[:] for row in grid]
grid_copy = [row[:] for row in grid]
grid_copy[0][0] = 99
print("grid unchanged:", grid[0])

# Lists passed to functions are NOT copied - the function can modify them.
def add_zero(lst):
    lst.append(0)

add_zero(x)
print("x after add_zero(x):", x)

# ---------------------------------------------------------------
# 7. STRINGS
# ---------------------------------------------------------------
print("\n--- 7. Strings ---")
s = "Hello, World"
print("s[0], s[-1], s[7:12]:", s[0], s[-1], s[7:12])
print("lower/upper:", s.lower(), "|", s.upper())
print("find 'World':", s.find("World"), "| find 'xyz':", s.find("xyz"))  # -1 if missing
print("'lo' in s:", "lo" in s)
print("split:", "a,b,c".split(","), "| words:", "  the quick  fox ".split())
print("join:", "-".join(["a", "b", "c"]))
print("strip:", "[" + "  hi  ".strip() + "]")
print("replace:", s.replace("World", "DSA"))
print("isdigit/isalpha/isalnum:", "123".isdigit(), "abc".isalpha(), "a1".isalnum())
print("reverse:", s[::-1])

# Strings are IMMUTABLE
try:
    s[0] = "J"
except TypeError:
    print("s[0] = 'J' -> TypeError (strings are immutable)")

# To "edit" a string: convert to a list, change it, join it back
chars = list(s)
chars[0] = "J"
print("edited:", "".join(chars))

# PERFORMANCE: building a string with += in a loop can be O(n^2).
# Collect pieces in a list, then join once -> O(n).
parts = []
for i in range(5):
    parts.append(str(i))
print("joined:", "".join(parts))

# Loop over characters
for ch in "abc":
    print(ch, ord(ch) - ord("a"), end=" | ")
print()

# Character frequency with a fixed-size list of 26 counters
counts = [0] * 26
for ch in "banana":
    counts[ord(ch) - ord("a")] += 1
print("a:", counts[0], "b:", counts[1], "n:", counts[ord("n") - ord("a")])

# Strings compare lexicographically (dictionary order)
print("'apple' < 'banana':", "apple" < "banana", "| 'Z' < 'a':", "Z" < "a")

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Rotate [1,2,3,4,5] right by 2 using slicing -> [4,5,1,2,3].
# 2. Build a 5x5 multiplication table with a nested comprehension.
# 3. Reverse the WORDS of "I love DSA" -> "DSA love I" (split + reverse + join).
# 4. Check if "listen" and "silent" are anagrams using sorted().