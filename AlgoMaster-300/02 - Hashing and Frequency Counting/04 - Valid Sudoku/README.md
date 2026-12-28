# 04. Valid Sudoku

**Difficulty:** Medium · **LeetCode:** [#36 — Valid Sudoku](https://leetcode.com/problems/valid-sudoku)

## What the Problem Asks
Determine if a partially filled `9 × 9` Sudoku `board` is valid (ignoring `"."` empty cells):
- Each row has digits `1–9` without repetition.
- Each column has digits `1–9` without repetition.
- Each of the nine `3 × 3` sub-boxes has digits `1–9` without repetition.

---

## Approach 1 — Three-Pass Unit Hash Maps (`soln-1.py`)

### Thinking Toward This Approach
- Validate each rule independently in three clean passes:
  1. All 9 rows.
  2. All 9 columns.
  3. All 9 `3 × 3` boxes (where box `b` starts at row `(b // 3) * 3` and col `(b % 3) * 3`).
- Use a fresh `seen` dictionary for every unit; if a non-`"."` digit is already in `seen`, return `False`.

### How It Solves the Problem
1. Pass 1: For each `row in 0..8`, check digits across `col in 0..8` with `seen`.
2. Pass 2: For each `col in 0..8`, check digits across `row in 0..8` with `seen`.
3. Pass 3: For each `box in 0..8`, compute `(start_row, start_col)` and check the 3×3 offsets with `seen`.
4. Return `True` if no duplicates were found.

### Complexity
- **Time Complexity:** `O(1)` (fixed `9 × 9 = 81` cells scanned 3 times = 243 checks).
- **Space Complexity:** `O(1)` (`seen` holds at most 9 digits per unit).

---

## Approach 2 — Single-Pass Grouped Hash Maps (`soln-2.py`)

### Thinking Toward This Approach
- Why scan the 81 cells three separate times when each cell `(r, c)` knows **all three units it belongs to**?
  - Row `r`
  - Column `c`
  - Sub-box `(r // 3, c // 3)`
- Check and record the digit in all three maps simultaneously in **one single pass**!

### How It Solves the Problem
1. Maintain `rows`, `cols`, and `boxes` (keyed by `(r // 3, c // 3)`).
2. For each `(r, c)` in `0..8 × 0..8`:
   - Skip if `board[r][c] == "."`.
   - Check if `val` already exists in `rows[r]`, `cols[c]`, or `boxes[(r // 3, c // 3)]`; if so, return `False`.
   - Mark `val` as seen in all three dictionaries.
3. Return `True`.

```text
Cell (r=4, c=7) = '5'
  → Row map: rows[4]
  → Col map: cols[7]
  → Box map: boxes[(4 // 3, 7 // 3)] = boxes[(1, 2)]
```

### Complexity
- **Time Complexity:** `O(1)` — visits each of the 81 fixed cells once with `O(1)` map lookups.
- **Space Complexity:** `O(1)` — row, column, and box maps together hold at most `81` entries total.
