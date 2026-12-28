# 07. Zigzag Conversion

**Difficulty:** Medium · **LeetCode:** [#6 — Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion)

## What the Problem Asks
Write string `s` in a zigzag pattern across `numRows` rows (down `numRows` rows, then diagonally up to row `0`), and return the string read **row by row**.

---

## Approach 1 — Row-Wise Cycle Jumping (`soln-1.py`)

### Thinking Toward This Approach
- Instead of simulating a 2D grid and moving a pointer up and down, notice that the zigzag pattern **repeats every `cycle = 2 * (numRows - 1)` characters**.
- For any row `r`:
  - Every vertical down-stroke character sits at `idx = r, r + cycle, r + 2*cycle, ...`.
  - For **interior rows** (`0 < r < numRows - 1`), there is also one diagonal character between consecutive down-strokes, located `step = cycle - 2 * r` steps ahead of `idx`.
- So we can jump directly through the indices of each row in order!

### How It Solves the Problem
1. Edge case: if `numRows == 1` or `numRows >= len(s)`, no zigzag happens — return `s`.
2. Compute `cycle = 2 * (numRows - 1)`.
3. For each `row` from `0` to `numRows - 1`:
   - Compute `step = cycle - 2 * row`.
   - Step `idx` from `row` by `cycle`:
     - Append `s[idx]` (down-stroke).
     - If `0 < row < numRows - 1` and `idx + step < len(s)`, also append `s[idx + step]` (diagonal-stroke).
4. Return `"".join(chars)`.

```text
s = "PAYPALISHIRING", numRows = 4  →  cycle = 2 * (4 - 1) = 6

Row 0 (step=6):  P           I           N         (idx: 0, 6, 12)
Row 1 (step=4):  A       L   S       I   G         (idx: 1, +4=5, 7, +4=11, 13)
Row 2 (step=2):  Y   A       H   R                 (idx: 2, +2=4, 8, +2=10)
Row 3 (step=0):  P           I                     (idx: 3, 9)

Output: "PINALSIGYAHRPI" ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(s)`.
  - *Why:* Every index from `0` to `n - 1` belongs to exactly one row and is appended to `chars` once; joining `n` characters takes `O(n)`.
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* `chars` stores all `n` characters before building the output string.
