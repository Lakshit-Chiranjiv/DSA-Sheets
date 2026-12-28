# 08. Number of Good Ways to Split a String

**Difficulty:** Medium · **LeetCode:** [#1525 — Number of Good Ways to Split a String](https://leetcode.com/problems/number-of-good-ways-to-split-a-string)

## What the Problem Asks
A split of string `s` into non-empty `left` and `right` substrings (`left + right == s`) is **good** if `left` and `right` have the **same number of distinct characters**. Return the number of good splits.

---

## Approach 1 — Dual-Map Split Balance with Exhaustion Counter (`soln-1.py`)

### Thinking Toward This Approach
- Imagine starting with the entire string on the right (`right_counts`), and **sliding the split divider one character right at a time**:
  - Each character `ch` moves **out of `right_counts`** and **into `left_counts`**.
- Instead of deleting keys from `right_counts`, track `exhausted_right_chars`: whenever `right_counts[ch]` drops to `0`, one fewer distinct character remains on the right!
  - `distinct_left = len(left_counts)`
  - `distinct_right = len(right_counts) - exhausted_right_chars`
- Note: on the very last character (`right` empty), `distinct_right == 0` while `distinct_left >= 1`, so it naturally won't falsely match!

### How It Solves the Problem
1. Count all characters of `s` in `right_counts`.
2. Initialize `left_counts = {}`, `exhausted_right_chars = 0`, `good_splits = 0`.
3. For each `ch` in `s`:
   - Add `ch` to `left_counts` and subtract `1` from `right_counts[ch]`.
   - If `right_counts[ch] == 0`, increment `exhausted_right_chars += 1`.
   - If `len(left_counts) == len(right_counts) - exhausted_right_chars`, increment `good_splits += 1`.
4. Return `good_splits`.

```text
s = "aacaba"
split "a" | "acaba":    left={a}(1)  vs right={a,c,b}(3) → no
split "aa" | "caba":    left={a}(1)  vs right={a,c,b}(3) → no
split "aac" | "aba":    left={a,c}(2) vs right={a,b}(2)   → good! (+1)
split "aaca" | "ba":    left={a,c}(2) vs right={a,b}(2)   → good! (+1)
split "aacab" | "a":    left={a,c,b}(3) vs right={a}(1)  → no
Total = 2 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(s)` — two linear passes over `s` with `O(1)` dictionary updates per character.
- **Space Complexity:** `O(k)` where `k` is the number of distinct characters in `s` (at most 26 lowercase letters).
