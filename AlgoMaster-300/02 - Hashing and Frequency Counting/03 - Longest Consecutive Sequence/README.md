# 03. Longest Consecutive Sequence

**Difficulty:** Medium · **LeetCode:** [#128 — Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence)

## What the Problem Asks
Given an unsorted array of integers `nums`, return the length of the longest sequence of consecutive integers (e.g. `[1, 2, 3, 4]`), in **`O(n)` time**.

---

## Approach 1 — Sequence-Start Forward Walk (`soln-1.py`)

### Thinking Toward This Approach
- Sorting takes `O(n log n)`, which is too slow. Put all numbers in a hash table `present` for `O(1)` membership lookup.
- **Why not count forward from every number?** Starting at `2`, `3`, and `4` in `[1, 2, 3, 4]` would re-walk the same sequence over and over (`O(n^2)`).
- **Key trick:** Only start walking forward when `num` is the **true start** of a streak — meaning **`(num - 1)` is NOT in `present`**! That guarantees every streak is walked **once total**.

### How It Solves the Problem
1. Insert every number into hash map `present[num] = True`.
2. Set `longest = 0`.
3. For each `num` in `present`:
   - If `(num - 1) not in present`:
     - Walk `next_num = num + 1` while `next_num in present`, incrementing `length` and `next_num`.
     - Update `longest = max(longest, length)`.
4. Return `longest`.

```text
nums = [100, 4, 200, 1, 3, 2]
present = {100, 4, 200, 1, 3, 2}

100: 99 not in present  → walk 100 (len=1)
4:   3 IS in present    → skip!
200: 199 not in present → walk 200 (len=1)
1:   0 not in present   → walk 1→2→3→4 (len=4) ✅
3:   2 IS in present    → skip!
2:   1 IS in present    → skip!
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Building `present` takes `O(n)`. In the second loop, even though there is an inner `while` loop, **only sequence heads** enter it, so every unique number is visited at most twice total (once by the outer loop, at most once by a `while` walk).
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* `present` stores all unique elements from `nums`.
