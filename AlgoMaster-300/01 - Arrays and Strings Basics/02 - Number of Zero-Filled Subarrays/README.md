# 02. Number of Zero-Filled Subarrays

**Difficulty:** Medium · **LeetCode:** [Number of Zero-Filled Subarrays](https://leetcode.com/problems/number-of-zero-filled-subarrays)

## What the Problem Asks
Given an integer array `nums`, return the total number of **contiguous subarrays** filled entirely with `0`.

---

## Approach 1 — Contiguous Zero-Run Subarray Formula (`soln-1.py`)

### Thinking Toward This Approach
- Any subarray inside a block of `k` consecutive `0`s is a valid zero-filled subarray.
- How many subarrays does a contiguous block of length `k` produce?
  - Length 1: `k` subarrays
  - Length 2: `k - 1` subarrays
  - ...
  - Length `k`: `1` subarray
  - Total = `1 + 2 + ... + k = k * (k + 1) // 2`
- So we can simply count the length `zero_run` of each maximal block of `0`s, apply the formula when the block ends, and sum them up.

### How It Solves the Problem
1. Keep `total_subarrays = 0` and `zero_run = 0`.
2. Loop through `nums`:
   - If `num == 0`, increment `zero_run += 1`.
   - Else if `zero_run > 0`, add `(zero_run * (zero_run + 1)) // 2` to `total_subarrays` and reset `zero_run = 0`.
3. After the loop, flush the final `zero_run` using the same formula (in case `nums` ends with `0`s).
4. Return `total_subarrays`.

```text
nums = [1, 3, 0, 0, 2, 0, 0, 0]
             └──┬─┘    └───┬──┘
           run = 2      run = 3
        2*3/2 = +3   3*4/2 = +6   → total = 9 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* We visit every element in `nums` exactly once in a single loop, doing `O(1)` work per element.
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Only two integer counters (`total_subarrays`, `zero_run`) are used regardless of input size.

---

## Approach 2 — Per-Index Zero Streak Accumulation (`soln-2.py`)

### Thinking Toward This Approach
- Instead of waiting for a zero block to end and applying `k * (k + 1) // 2`, notice what happens **as you step onto each `0`**:
  - 1st `0` adds `1` new subarray (`[0]`).
  - 2nd `0` adds `2` new subarrays (`[0]`, `[0,0]`).
  - 3rd `0` adds `3` new subarrays (`[0]`, `[0,0]`, `[0,0,0]`).
- Adding `streak` at every `0` naturally computes `1 + 2 + ... + k` on the fly — **no formula and no post-loop flush needed!**

### How It Solves the Problem
1. Keep `total_subarrays = 0` and `streak = 0`.
2. For each `num` in `nums`:
   - If `num == 0`: increment `streak += 1` and add `streak` to `total_subarrays`.
   - Else: reset `streak = 0`.
3. Return `total_subarrays`.

```text
nums   = [ 0,  0,  0,  2,  0,  0 ]
streak =   1   2   3   0   1   2
added  =  +1  +2  +3  +0  +1  +2  → total = 9 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Single linear pass over all `n` elements with constant-time integer additions.
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Only two integer variables (`total_subarrays`, `streak`) are maintained.
