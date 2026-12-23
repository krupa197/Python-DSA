# 00 - How to Solve a Problem (read this before any topic)

Knowing data structures is not enough. You also need a **repeatable method** for
problems you have never seen. Use these 7 steps on every exercise in this course.

---

## The 7-step method

### 1. Understand: restate the problem in your own words
- What exactly is the **input**? (type, size, sorted?, negatives?, duplicates?, empty?)
- What exactly is the **output**? (a value, an index, a list, True/False?)
- Write one sentence: "Given ___, return ___ such that ___."

### 2. Examples: work 2-3 by hand, on paper
- One normal example.
- One **edge case**: empty input, one element, all the same, all negative, already sorted.
- Solve them **by hand** without code. Watch what your brain does. That is often the algorithm.

### 3. Brute force: the simplest correct idea
- "Try every possibility" is almost always possible: every pair, every subarray, every subset.
- Say its complexity, for example: "two nested loops, O(n^2)".
- A correct slow solution beats a fast wrong one. Write it first if you are stuck.

### 4. Optimize: find the repeated or wasted work
Ask these questions, in this order:

| Question | Typical tool |
|---|---|
| Am I searching for something again and again? | **hash map / set** (O(1) lookup) |
| Is the input sorted, or can I sort it? | **two pointers**, **binary search** |
| Am I recomputing sums over ranges? | **prefix sums**, **sliding window** |
| Do I need the "most recent unmatched" thing? | **stack** |
| Do I process things in arrival order / level by level? | **queue / BFS** |
| Do I always need the smallest or largest so far? | **heap** |
| Is it about connections between things? | **graph** (BFS / DFS / union-find) |
| Is it about prefixes of words? | **trie** |
| Does the answer for n depend on smaller answers? | **recursion + memoization** |

Then use the **input size** to pick a target complexity:

| n up to | Target |
|---|---|
| 20 | O(2^n) is fine |
| 5,000 | O(n^2) is fine |
| 1,000,000 | O(n log n) or O(n) |

### 5. Plan: write the steps in comments before you code
```python
# 1. build a dict value -> index
# 2. for each x, check if target - x is in the dict
# 3. return the two indexes
```

### 6. Code: translate the plan
Use clear names (`left`, `right`, `seen`, `count`). Keep it simple.

### 7. Test: dry-run, then run
- **Dry-run** your code by hand on your small example, line by line, tracking variables.
- Check the edge cases from step 2.
- State the final **time and space complexity**.

---

## Worked example - "Longest substring without repeating characters"

**Problem:** given a string `s`, return the length of the longest substring
with no repeated characters.

**1. Understand.** Input is a string, which may be empty. Output is an integer.
"Substring" means contiguous characters.

**2. Examples.**
- `"abcabcbb"` gives 3 (`"abc"`).
- `"bbbb"` gives 1.
- `""` gives 0.

**3. Brute force.** Check every substring and test whether its characters are
unique. There are O(n^2) substrings and each check costs O(n), so this is O(n^3).

**4. Optimize.**
- *Am I recomputing over ranges?* Yes. When `"abc"` is valid and I add `"a"`,
  I don't need to restart. I only need to drop characters from the left until the
  first `"a"` is gone. That is a **variable sliding window**.
- *Am I searching repeatedly?* Yes: "is this character already in the window?"
  A **set** answers that in O(1).
- The result is O(n), because each character enters and leaves the window at most once.

**5. Plan.**
```
left = 0, window = empty set, best = 0
for each right, char:
    while char is in window: remove s[left] from window, left += 1
    add char to window
    best = max(best, right - left + 1)
```

**6. Code.**
```python
def longest_unique(s):
    window = set()
    left = best = 0
    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best
```

**7. Test.** Dry-run `"abca"`:

| right | ch | window after | left | best |
|---|---|---|---|---|
| 0 | a | {a} | 0 | 1 |
| 1 | b | {a,b} | 0 | 2 |
| 2 | c | {a,b,c} | 0 | 3 |
| 3 | a | {b,c,a} | 1 | 3 |

The answer is 3, which is correct. The empty string skips the loop and returns 0,
which is also correct. Time is O(n), and space is O(size of the alphabet).

---

## How the exercises are built to train you

Every `exercises.py` in this course goes from easy to hard:

| Level | What it trains |
|---|---|
| **Warm-up** | Using the data structure correctly (no tricks) |
| **Core** | The standard patterns of the topic, as in interviews |
| **Challenge** | Combining patterns, or a problem that needs the 7 steps |

Each problem comes with **hints**, and the later hints give away more. Read one hint,
then try again before reading the next.

## When you are stuck (in this order)
1. Go back to step 2 and solve a *smaller* example by hand.
2. Write the brute force, even if it is slow.
3. Go through the question table in step 4.
4. Read **one** hint.
5. After 30-40 minutes, read the solution. Then **close it and write the solution
   yourself from memory**. Re-solve it again 2-3 days later.

## Keep a mistake log
Keep a file `my_notes.md` with one line per missed problem:
`problem - what I missed - the key idea`. Reread it every week. This is the
fastest way to improve.