# 07. Number of Good Pairs

**Difficulty:** Easy · **LeetCode:** [#1512 — Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs)

## What the Problem Asks
Given an integer array `nums`, return the number of **good pairs** `(i, j)` where `nums[i] == nums[j]` and `i < j`.

---

## Approach 1 — Frequency Combinatorial Pairs (`soln-1.py`)

### Thinking Toward This Approach
- If a number appears `c` times, **every pair of those `c` positions** forms one valid `(i, j)` with `i < j`.
- How many ways can we pick 2 positions out of `c`? `c * (c - 1) // 2`!
- So count frequencies first, then apply the formula to each unique value.

### How It Solves the Problem
1. Count frequency of each `num` into `freq`.
2. Sum `(count * (count - 1)) // 2` over `freq.values()`.
3. Return `pairs`.

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)` — one pass to count, one pass over unique values.
- **Space Complexity:** `O(k)` where `k` is the number of distinct integers in `nums`.

---

## Approach 2 — Single-Pass Running Pair Count (`soln-2.py`)

### Thinking Toward This Approach
- Instead of counting everything first and applying `c*(c-1)//2` at the end, notice what happens **as you arrive at a value `num`**:
  - If `num` has already appeared `prior_count` times to your left, this new index forms **`prior_count` new good pairs** with those earlier indices!
- Adding `0 + 1 + 2 + ... + (c - 1)` on the fly equals `c * (c - 1) // 2` in **one single pass**.

### How It Solves the Problem
1. Keep `seen = {}` and `good_pairs = 0`.
2. For each `num` in `nums`:
   - `prior_count = seen.get(num, 0)`
   - `good_pairs += prior_count`
   - `seen[num] = prior_count + 1`
3. Return `good_pairs`.

```text
nums = [1, 2, 3, 1, 1, 3]
  1: +0 (seen[1]=1)
  2: +0 (seen[2]=1)
  3: +0 (seen[3]=1)
  1: +1 (seen[1]=2)
  1: +2 (seen[1]=3)
  3: +1 (seen[3]=2)  → total = 4 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)` — single pass with `O(1)` dictionary lookups.
- **Space Complexity:** `O(k)` where `k` is the number of distinct integers in `nums`.
