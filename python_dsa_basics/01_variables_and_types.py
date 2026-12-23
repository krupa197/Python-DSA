"""
LESSON 01 - Variables, Types and Operators
==========================================
Run:  python 01_variables_and_types.py

Python is dynamically typed. You don't declare types, the value has the type.
"""

# ---------------------------------------------------------------
# 1. VARIABLES - a name that points to a value
# ---------------------------------------------------------------
x = 10          # int
pi = 3.14       # float
name = "Alice"  # str
is_ok = True    # bool (True / False, capitalized!)
nothing = None  # None = "no value" (like null)

print("--- 1. Basic types ---")
print(x, type(x))
print(pi, type(pi))
print(name, type(name))
print(is_ok, type(is_ok))
print(nothing, type(nothing))

# Multiple assignment and SWAP (used constantly in sorting algorithms)
a, b = 1, 2
a, b = b, a          # swap without a temp variable
print("after swap a =", a, "b =", b)

# ---------------------------------------------------------------
# 2. ARITHMETIC OPERATORS - know these cold for DSA
# ---------------------------------------------------------------
print("\n--- 2. Arithmetic ---")
print("7 + 2  =", 7 + 2)
print("7 - 2  =", 7 - 2)
print("7 * 2  =", 7 * 2)
print("7 / 2  =", 7 / 2)    # 3.5  -> '/' ALWAYS gives a float
print("7 // 2 =", 7 // 2)   # 3    -> floor (integer) division  <-- use for indexes!
print("7 % 2  =", 7 % 2)    # 1    -> remainder (modulo)
print("2 ** 10 =", 2 ** 10) # 1024 -> power

# DSA uses:
#   mid = (left + right) // 2     -> binary search middle index
#   n % 2 == 0                    -> is n even?
#   n % 10                        -> last digit of n
#   n // 10                       -> remove last digit
n = 1234
print("last digit of", n, "=", n % 10, "| without last digit =", n // 10)

# Careful with negatives: // floors toward minus infinity
print("-7 // 2 =", -7 // 2)        # -4 (not -3!)
print("int(-7 / 2) =", int(-7 / 2))  # -3 (truncates toward zero)

# ---------------------------------------------------------------
# 3. BIG INTEGERS - Python ints never overflow
# ---------------------------------------------------------------
print("\n--- 3. Big integers ---")
print("2 ** 100 =", 2 ** 100)
# Many problems ask "return answer modulo 10^9 + 7"
MOD = 10 ** 9 + 7
print("2**100 % MOD =", pow(2, 100, MOD))   # fast modular power, built in

# ---------------------------------------------------------------
# 4. INFINITY - starting value for min / max searches
# ---------------------------------------------------------------
print("\n--- 4. Infinity ---")
INF = float("inf")
smallest = INF
for v in [5, 3, 8]:
    if v < smallest:
        smallest = v
print("smallest =", smallest)
print("-INF < -10**18 ?", -INF < -10 ** 18)

# ---------------------------------------------------------------
# 5. COMPARISON AND LOGICAL OPERATORS
# ---------------------------------------------------------------
print("\n--- 5. Comparison & logic ---")
print("3 == 3:", 3 == 3, "| 3 != 4:", 3 != 4)
print("chained 1 < 5 < 10:", 1 < 5 < 10)       # Python allows chaining!
print("True and False:", True and False)
print("True or False:", True or False)
print("not True:", not True)

# Short-circuit: right side is NOT evaluated if not needed.
# Very useful for bounds checks in grids:
arr = [1, 2, 3]
i = 5
if i < len(arr) and arr[i] == 3:   # arr[i] never runs, so no IndexError
    print("found")
else:
    print("index", i, "out of range - safely skipped")

# Truthiness: these are all "False" in an if: 0, 0.0, "", [], {}, set(), None
print("bool([]) =", bool([]), "| bool([0]) =", bool([0]), "| bool('') =", bool(""))

# 'is' vs '==' : use 'is' only for None
val = None
print("val is None:", val is None)

# ---------------------------------------------------------------
# 6. TYPE CONVERSION AND INPUT
# ---------------------------------------------------------------
print("\n--- 6. Conversion ---")
print(int("42") + 1, float("2.5"), str(99) + "!", int(3.99))
print("ord('a') =", ord("a"), "| chr(98) =", chr(98))
# ord/chr let you map letters to 0..25:  ord(c) - ord('a')
print("index of 'd' in alphabet =", ord("d") - ord("a"))

# Reading input (used on HackerRank / Codeforces style judges):
#   n = int(input())                       -> one integer
#   nums = list(map(int, input().split())) -> "1 2 3" -> [1, 2, 3]
line = "4 8 15 16"                         # pretend this came from input()
nums = list(map(int, line.split()))
print("parsed:", nums)

# ---------------------------------------------------------------
# 7. F-STRINGS - easiest way to print
# ---------------------------------------------------------------
print("\n--- 7. f-strings ---")
score = 92.4567
print(f"{name} scored {score:.2f} points, x squared is {x * x}")

# ---------------------------------------------------------------
# TRY IT
# ---------------------------------------------------------------
# 1. Compute the sum of digits of 98765 using only % and // in a loop.
# 2. Print (17 // 5, 17 % 5) and check that 5 * q + r == 17.
# 3. What is -17 // 5 and -17 % 5? Predict first, then run.