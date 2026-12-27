# 03. Rotate Array

**Difficulty:** Medium · **LeetCode:** [Rotate Array](https://leetcode.com/problems/rotate-array)

## What the Problem Asks
Given an integer array `nums`, rotate its elements to the **right** by `k` steps **in-place** (modifying `nums` directly).

> **Key first step in all approaches:** `k %= n`. Rotating an array of length `n` by `n` steps brings every element back to where it started, so only `k % n` steps matter (and if `k == 0`, return immediately).

---

## Approach 1 — Extra-Array Two-Segment Copy (`soln-1.py`)

### Thinking Toward This Approach
- Rotating right by `k` simply moves the **last `k` elements** to the front and shifts the **first `n - k` elements** right behind them.
- The easiest way to avoid overwriting values before reading them is to build the result in a separate list `rotated`, then copy it back into `nums`.

### How It Solves the Problem
1. Normalize `k %= n`; return early if `k == 0`.
2. Append `nums[n - k :]` into `rotated`, then append `nums[: n - k]`.
3. Copy every element of `rotated` back into `nums[idx]`.

```text
nums = [1, 2, 3, 4 | 5, 6, 7],  k = 3
        └── n - k ─┘  └─ k ─┘
rotated = [5, 6, 7] + [1, 2, 3, 4] = [5, 6, 7, 1, 2, 3, 4] ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Slicing and appending touches `n` elements (`O(n)`), and copying back into `nums` loops over `n` indices (`O(n)`), giving `O(2n) = O(n)`.
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* The temporary `rotated` list (and slices) stores all `n` elements.

---

## Approach 2 — Three-Step In-Place Array Reversal (`soln-2.py`)

### Thinking Toward This Approach
- Can we achieve the exact same `[last k] + [first n - k]` arrangement **without extra memory**?
- Notice: if you **reverse the entire array**, the last `k` elements move to the front `[0 .. k-1]`, and the first `n - k` elements move to `[k .. n-1]`.
- Their internal order is just backwards — so **reverse each of the two halves** back to normal!

### How It Solves the Problem
1. Normalize `k %= n`; return early if `k == 0`.
2. Reverse the full array `nums[0 .. n-1]`.
3. Reverse the first `k` elements `nums[0 .. k-1]`.
4. Reverse the remaining elements `nums[k .. n-1]`.

```text
Start:            [1, 2, 3, 4, 5, 6, 7]   (k = 3)
1. Reverse all:   [7, 6, 5 | 4, 3, 2, 1]
2. Reverse 0..2:  [5, 6, 7 | 4, 3, 2, 1]
3. Reverse 3..6:  [5, 6, 7 | 1, 2, 3, 4]  ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Step 1 swaps `n/2` pairs (`O(n)`), and Steps 2 & 3 together swap `n/2` pairs (`O(n)`). Every element is swapped at most twice.
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Swaps happen in-place using only `left` and `right` integer pointers.

---

## Approach 3 — Cyclic Element Replacement (`soln-3.py`)

### Thinking Toward This Approach
- Every element at index `i` knows its exact final destination: `(i + k) % n`.
- If we place element `0` at `(0 + k) % n`, that kicks out whatever was sitting there — so why not pick up that displaced element and immediately put *it* at its own destination, chaining jumps until we return to `0`?

### Two Common Doubts (Explained Clearly)

#### 1. Why don't we lose data while jumping and swapping?
Think of `held_value` as **holding one element in your hand**:
1. Before the inner loop, you pick up `nums[start]` into `held_value`. Conceptually, seat `start` is now **empty/waiting** to be filled last.
2. At each jump `next_idx = (current_idx + k) % n`:
   ```python
   nums[next_idx], held_value = held_value, nums[next_idx]
   ```
   Python evaluates the right side first (`held_value`, `nums[next_idx]`), then assigns both simultaneously:
   - What was in your hand goes into its final seat `nums[next_idx]`.
   - What used to live at `nums[next_idx]` is now safely in your hand (`held_value`).
3. Because every index has **exactly one** source `(idx - k) % n` and **exactly one** destination `(idx + k) % n`, the chain can never collide mid-way — it **must** land back on `start`, filling that very first empty seat! Nothing is ever overwritten before being picked up.

#### 2. How are we sure EVERY element gets covered?
- Jumping by `+k (mod n)` partitions the array into **disjoint (non-overlapping) cycles**.
- Sometimes there is **1 big cycle**, and sometimes there are **multiple smaller cycles** (specifically `g = gcd(n, k)` cycles, each of length `n / g`):
  - **Example (`n = 4, k = 2`, `gcd = 2`):**
    - Cycle starting at `0`: `0 → 2 → 0` (places **2** elements; `placed_count = 2 < 4`).
    - Outer loop sees `placed_count < n`, so it increments `start` to `1`.
    - Cycle starting at `1`: `1 → 3 → 1` (places the remaining **2** elements; `placed_count = 4 == n` → done!).
- **Why `start += 1` never repeats an already-visited cycle:**
  Every element in the cycle starting at `0` has indices `0, k, 2k, ... (mod n)`, which are all multiples of `g = gcd(n, k)` (so `idx % g == 0`).
  More generally, starting at `start` only ever visits indices with `idx % g == start % g`.
  Therefore, `start = 0, 1, 2, ..., g - 1` each belong to a **completely fresh cycle**, and by the time `start` reaches `g`, **all `n` elements have been placed** (`placed_count == n`)!

### How It Solves the Problem
1. Normalize `k %= n`; return early if `k == 0`.
2. Track `placed_count = 0` and `start = 0`.
3. While `placed_count < n`:
   - Pick up `held_value = nums[start]` at `current_idx = start`.
   - Repeatedly jump `next_idx = (current_idx + k) % n`, swap `nums[next_idx]` with `held_value`, advance `current_idx = next_idx`, and increment `placed_count += 1` until `current_idx == start`.
   - Move to the next cycle with `start += 1`.

### Complexity
- **Time Complexity:** `O(n)` where `n = len(nums)`.
  - *Why:* Each element is placed into its final index **once** (`placed_count` increments exactly `n` times across all cycles combined). Even though there are nested `while` loops, the inner body executes `n` times total.
- **Space Complexity:** `O(1)` auxiliary space.
  - *Why:* Only integer counters/indices (`placed_count`, `start`, `current_idx`, `next_idx`) and one `held_value` variable are stored.
