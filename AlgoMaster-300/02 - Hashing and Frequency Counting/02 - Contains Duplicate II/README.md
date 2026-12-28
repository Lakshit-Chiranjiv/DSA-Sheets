# 02. Contains Duplicate II

**Difficulty:** Easy · **LeetCode:** [#219 — Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii)

## What the Problem Asks
Given an integer array `nums` and an integer `k`, return `True` if there are two distinct indices `i` and `j` such that `nums[i] == nums[j]` and `abs(i - j) <= k`.

---

## Approach 1 — Last-Seen Index Map (`soln-1.py`)

### Thinking Toward This Approach
- As we scan left-to-right at index `idx`, we only need to check the **most recent** previous index of `num` — because if even the closest earlier copy is more than `k` steps away, all older copies are even farther!
- Store `last_seen[num] = idx` in a hash map.

### How It Solves the Problem
1. Initialize empty dict `last_seen`.
2. Loop `(idx, num)` over `nums`:
   - If `num in last_seen` and `idx - last_seen[num] <= k`: return `True`.
   - Update `last_seen[num] = idx`.
3. Return `False`.

```text
nums = [1, 2, 3, 1],  k = 3
idx 0: last_seen = {1: 0}
idx 1: last_seen = {1: 0, 2: 1}
idx 2: last_seen = {1: 0, 2: 1, 3: 2}
idx 3: 1 in last_seen & 3 - 0 <= 3  → True ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Single pass through `nums` with `O(1)` average hash map lookup and update per element.
- **Space Complexity:** `O(n)` worst-case auxiliary space.
  - *Why:* If all elements are distinct, `last_seen` stores all `n` numbers.

---

## Approach 2 — Fixed-Distance Sliding Window Set (`soln-2.py`)

### Thinking Toward This Approach
- Instead of storing every element ever seen, realize we **only care about the last `k` elements** (`[i - k .. i - 1]`).
- Keep a `window` set of size at most `k`. Before adding `nums[i]`, check if it's already in `window`. Afterward, if `i >= k`, evict `nums[i - k]` that just fell out of range!

### How It Solves the Problem
1. If `k <= 0`: return `False` (two distinct indices need distance `>= 1`).
2. Initialize empty set `window`.
3. For `i, num` in `enumerate(nums)`:
   - If `num in window`: return `True`.
   - Add `num` to `window`.
   - If `i >= k`: remove `nums[i - k]` from `window`.
4. Return `False`.

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Each element is checked, inserted into `window`, and evicted at most once (`O(1)` average set operations).
- **Space Complexity:** `O(min(n, k))` auxiliary space.
  - *Why:* `window` never holds more than `k` elements (and at most `n` if `k > n`).
