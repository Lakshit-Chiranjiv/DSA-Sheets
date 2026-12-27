# 04. Increasing Triplet Subsequence

**Difficulty:** Medium · **LeetCode:** [#334 — Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence)

## What the Problem Asks
Given an integer array `nums`, return `True` if there exist three indices `i < j < k` such that `nums[i] < nums[j] < nums[k]` (they do **not** need to be adjacent). Otherwise return `False`.

---

## Approach 1 — Two-Threshold Greedy Scan (`soln-1.py`)

### Thinking Toward This Approach
- We don't need to remember *all* increasing pairs — we only care about keeping the **smallest possible** `first` and the **smallest possible** `second` (with `first < second`) so it's as easy as possible for a future number to beat both!
- As we scan left-to-right:
  - If `num <= first`: make it our new smallest `first`.
  - Else if `num <= second`: `num > first`, so `(first, num)` is a valid increasing pair — save `num` as our new tighter `second`.
  - Else (`num > second`): we found a 3rd number strictly bigger than `second` (and therefore strictly bigger than an element before `second`) → return `True`!

> **Important "Why does overwriting `first` still work?" check:**  
> Suppose `nums = [10, 20, 5, 30]`.  
> - At `20`: `first = 10, second = 20`.  
> - At `5`: `first` updates to `5` (which sits *after* `20`).  
> - At `30`: `30 > second (20)` → returns `True`.  
> Even though `first` is now `5`, `second = 20` is proof that an earlier number (`10`) existed **before** `20`! So `(10, 20, 30)` is guaranteed valid. Lowering `first` to `5` only helps if a smaller `second` shows up later.

### How It Solves the Problem
1. Initialize `first = inf` and `second = inf`.
2. For each `num` in `nums`:
   - If `num <= first`: set `first = num`.
   - Else if `num <= second`: set `second = num`.
   - Else: return `True`.
3. If the loop finishes without finding a 3rd element, return `False`.

```text
nums = [20, 100, 10, 12, 5, 13]
  20  → first=20, second=∞
 100  → first=20, second=100    (pair: 20 < 100)
  10  → first=10, second=100    (lower 1st threshold)
  12  → first=10, second=12     (tighter pair: 10 < 12!)
   5  → first=5,  second=12     (10 < 12 still valid behind 12)
  13  → 13 > 12  → return True! (triplet: 10 < 12 < 13) ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Single pass through `nums`, performing at most two comparisons and one variable update per element (`O(1)` per step).
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Only two threshold variables (`first`, `second`) are maintained regardless of array size.
