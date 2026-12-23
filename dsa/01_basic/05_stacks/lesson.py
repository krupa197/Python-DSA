"""
DSA LEVEL 1 - TOPIC 5: STACKS
=============================
Run:  python lesson.py

Prerequisite: 01_arrays, 04_linked_lists.

Contents
  1. What a stack is (LIFO)
  2. A stack from scratch (array-based and linked-list-based)
  3. Pattern: matching pairs (brackets)
  4. Pattern: undo / "remove the most recent" (backspace strings)
  5. Pattern: evaluating expressions (postfix / RPN)
  6. Pattern: monotonic stack (next greater element)
  7. Pattern: monotonic stack for areas (largest rectangle)
  8. Pattern: stack that remembers extra info (min stack)
  9. Stack replaces recursion (iterative DFS)
 10. How to recognize which pattern to use
"""

# =================================================================
# 1. WHAT A STACK IS
# =================================================================
# LIFO = Last In, First Out. Like a pile of plates: you add to the top
# and take from the top.
#
#   push 1, push 2, push 3        pop -> 3, pop -> 2
#
#      | 3 |  <- top
#      | 2 |
#      | 1 |
#      +---+
#
# Operations (all O(1)): push, pop, peek (look at the top), is_empty.
# Real uses: undo in editors, the browser back button, the function CALL
# STACK that makes recursion work, and parsing code / expressions.

# =================================================================
# 2. A STACK FROM SCRATCH
# =================================================================
# In Python, a list IS a stack: append() pushes, pop() pops, both O(1).
# Below are two implementations so you see what happens underneath.


class ArrayStack:
    def __init__(self):
        self._items = []

    def push(self, x):              # O(1) amortized
        self._items.append(x)

    def pop(self):                  # O(1)
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):                 # O(1)
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


class _Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class LinkedStack:
    """The top of the stack is the head of a linked list: push/pop at the head."""

    def __init__(self):
        self._head = None
        self._size = 0

    def push(self, x):              # O(1), never needs resizing
        self._head = _Node(x, self._head)
        self._size += 1

    def pop(self):                  # O(1)
        if self._head is None:
            raise IndexError("pop from empty stack")
        val = self._head.val
        self._head = self._head.next
        self._size -= 1
        return val

    def peek(self):
        if self._head is None:
            raise IndexError("peek at empty stack")
        return self._head.val

    def is_empty(self):
        return self._head is None

    def __len__(self):
        return self._size


print("=== 2. Stacks from scratch ===")
for cls in (ArrayStack, LinkedStack):
    st = cls()
    for x in [1, 2, 3]:
        st.push(x)
    print(f"{cls.__name__}: peek={st.peek()} pop={st.pop()} pop={st.pop()} "
          f"len={len(st)} empty={st.is_empty()}")

# =================================================================
# 3. MATCHING PAIRS
# =================================================================
# The most recent OPEN bracket must be closed first. "Most recent" = top of
# a stack.
print("\n=== 3. Matching brackets ===")


def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack                 # leftover openers -> invalid


for t in ["([]{})", "([)]", "(((", "))"]:
    print(f"  is_valid({t!r}) = {is_valid(t)}")


# Depth of nesting: the stack's size at its biggest
def max_depth(s):
    depth = best = 0
    for ch in s:
        if ch == "(":
            depth += 1
            best = max(best, depth)
        elif ch == ")":
            depth -= 1
    return best


print("max_depth('(1+(2*3)+((8)/4))+1') =", max_depth("(1+(2*3)+((8)/4))+1"))
# Note: when only ONE bracket type exists, a counter is enough (a stack of
# identical items only needs its size).

# =================================================================
# 4. UNDO: REMOVE THE MOST RECENT
# =================================================================
print("\n=== 4. Backspace ===")


def apply_backspaces(s):
    """'#' deletes the previous character: 'ab#c' -> 'ac'."""
    stack = []
    for ch in s:
        if ch == "#":
            if stack:
                stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


print("apply_backspaces('ab##c#d') =", repr(apply_backspaces("ab##c#d")))


# Remove adjacent duplicates repeatedly: "abbaca" -> "ca"
def remove_adjacent_duplicates(s):
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()              # this char cancels the previous one
        else:
            stack.append(ch)
    return "".join(stack)


print("remove_adjacent_duplicates('abbaca') =", remove_adjacent_duplicates("abbaca"))

# =================================================================
# 5. EVALUATING EXPRESSIONS
# =================================================================
# Postfix (Reverse Polish Notation) puts the operator AFTER its operands:
#   "3 4 + 2 *"  means  (3 + 4) * 2 = 14
# Numbers are pushed; an operator pops two, computes, pushes the result.
print("\n=== 5. Postfix evaluation ===")


def eval_rpn(tokens):
    stack = []
    for tok in tokens:
        if tok in "+-*/":
            b = stack.pop()          # careful: the SECOND operand comes off first
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))   # truncate toward zero
        else:
            stack.append(int(tok))
    return stack[0]


print("eval_rpn('3 4 + 2 *') =", eval_rpn("3 4 + 2 *".split()))
print("eval_rpn('4 13 5 / +') =", eval_rpn("4 13 5 / +".split()))

# =================================================================
# 6. MONOTONIC STACK - NEXT GREATER ELEMENT
# =================================================================
# For each element, find the first LARGER element to its right.
# Brute force: scan right from every element -> O(n^2).
#
# Keep a stack of indexes whose answer is still unknown. Their values are
# DECREASING from bottom to top. When a bigger value x arrives, it is the
# answer for every smaller value on top: pop them all.
# Each index is pushed once and popped once -> O(n).
print("\n=== 6. Monotonic stack ===")


def next_greater(nums):
    result = [-1] * len(nums)
    stack = []                        # indexes, values decreasing
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x   # x is the answer for that index
        stack.append(i)
    return result


print("next_greater([2,1,2,4,3]) =", next_greater([2, 1, 2, 4, 3]))
# Dry run for [2, 1, 2, 4, 3]:
#   i=0 x=2 stack=[]      -> push 0          stack=[0]
#   i=1 x=1 2>1           -> push 1          stack=[0,1]
#   i=2 x=2 pop 1 (1<2)   -> result[1]=2,  2<2? no, push 2   stack=[0,2]
#   i=3 x=4 pop 2, pop 0  -> result[2]=4, result[0]=4, push 3  stack=[3]
#   i=4 x=3 4>3           -> push 4          stack=[3,4]   (no greater: -1)


# Same pattern, answer = DISTANCE: days until a warmer temperature
def days_until_warmer(temps):
    result = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


print("days_until_warmer([73,74,75,71,69,72,76,73]) =",
      days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]))

# =================================================================
# 7. MONOTONIC STACK - LARGEST RECTANGLE IN A HISTOGRAM
# =================================================================
# Each bar can be the HEIGHT of a rectangle that extends left and right until
# a shorter bar. With an increasing stack: when a bar is popped, the current
# index is its right limit and the new stack top is its left limit.
print("\n=== 7. Largest rectangle ===")


def largest_rectangle(heights):
    stack = []                        # indexes, heights increasing
    best = 0
    for i, h in enumerate(heights + [0]):   # the 0 flushes the stack at the end
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best


print("largest_rectangle([2,1,5,6,2,3]) =", largest_rectangle([2, 1, 5, 6, 2, 3]))

# =================================================================
# 8. A STACK THAT REMEMBERS EXTRA INFO
# =================================================================
# Store, with each item, the minimum of everything at or below it.
# Then the current minimum is always on top: O(1) get_min.
print("\n=== 8. Min stack ===")


class MinStack:
    def __init__(self):
        self._stack = []              # (value, min_so_far)

    def push(self, x):
        current_min = min(x, self._stack[-1][1]) if self._stack else x
        self._stack.append((x, current_min))

    def pop(self):
        return self._stack.pop()[0]

    def top(self):
        return self._stack[-1][0]

    def get_min(self):
        return self._stack[-1][1]


ms = MinStack()
for x in [5, 2, 7, 1]:
    ms.push(x)
print("min:", ms.get_min(), "| pop", ms.pop(), "| min:", ms.get_min(),
      "| pop", ms.pop(), "| min:", ms.get_min())

# =================================================================
# 9. A STACK REPLACES RECURSION
# =================================================================
# Recursion uses Python's call stack, which is limited (~1000 levels).
# Any recursive DFS can be rewritten with your own stack - no limit.
print("\n=== 9. Iterative DFS ===")
graph = {1: [2, 3], 2: [4], 3: [4, 5], 4: [], 5: []}


def dfs_iterative(start):
    seen, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for nbr in reversed(graph[node]):   # reversed: visit neighbours in order
            stack.append(nbr)
    return order


print("dfs_iterative(1) =", dfs_iterative(1))

# =================================================================
# 10. WHICH PATTERN?
# =================================================================
#   "valid parentheses", "matching", "nested"        -> stack of openers
#   "backspace", "undo", "cancel adjacent"           -> push / pop as you go
#   "evaluate", "calculator", "decode k[...]"        -> stack of values / states
#   "next greater / smaller", "days until", "span"   -> monotonic stack
#   "largest rectangle", "trapping rain water"       -> monotonic stack + widths
#   "get min / max in O(1)"                          -> stack storing extra info
#   deep recursion would overflow                    -> explicit stack
print("\nDone. Now open exercises.py!")