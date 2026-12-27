# 05. Majority Element

**Difficulty:** Easy · **LeetCode:** [#169 — Majority Element](https://leetcode.com/problems/majority-element)

## What the Problem Asks
Given an integer array `nums` of size `n`, return the **majority element** — the element that appears **more than `⌊n / 2⌋` times** (guaranteed to exist).

---

## Approach 1 — Sorted Midpoint Selection (`soln-1.py`)

### Thinking Toward This Approach
- If an element takes up **more than half** of the array, then once all identical values are grouped together by sorting, it is too long to fit on just the left half or just the right half.
- No matter where it starts or ends, **it must pass over the exact middle index `n // 2`**.

### How It Solves the Problem
1. Sort `nums` in-place (`nums.sort()`).
2. Return `nums[len(nums) // 2]`.

```text
nums   = [2, 2, 1, 1, 1, 2, 2]   (n = 7, midpoint = 7 // 2 = 3)
sorted = [1, 1, 1, 2, 2, 2, 2]
                   ▲
                 idx 3 → 2 ✅
```

### Complexity
- **Time Complexity:** `O(n log n)` where `n = len(nums)`.
  - *Why:* Sorting the `n` elements dominates the runtime; indexing `nums[n // 2]` is `O(1)`.
- **Space Complexity:** `O(n)` worst-case auxiliary space in Python.
  - *Why:* Python's `list.sort()` (Timsort) uses up to `O(n)` temporary space internally.

---

## Approach 2 — Pairwise Majority Cancellation Scan / Boyer-Moore Voting (`soln-2.py`)

### Thinking Toward This Approach
- Imagine pairing up two **different** elements and throwing both away.
- Because the majority element occurs **more than `n / 2` times**, even if every single non-majority element pairs off with a majority element and cancels out, **at least one copy of the majority element will survive**.
- So instead of sorting or using a hash map, keep one `candidate` and a `balance` counter.

### How It Solves the Problem
1. Initialize `candidate = None` and `balance = 0`.
2. For each `num` in `nums`:
   - If `balance == 0`: pick `candidate = num` and set `balance = 1` (previous elements canceled each other out).
   - Else if `num == candidate`: increment `balance += 1`.
   - Else: decrement `balance -= 1` (cancel one vote against a different value).
3. Return `candidate`.

```text
nums      = [ 2,  2,  1,  1,  1,  2,  2 ]
candidate =   2   2   2   2   1   1   2
balance   =   1   2   1   0   1   0   1  → survivor = 2 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Single pass through all `n` elements with `O(1)` work per element.
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Only two variables (`candidate` and `balance`) are stored regardless of input size.
