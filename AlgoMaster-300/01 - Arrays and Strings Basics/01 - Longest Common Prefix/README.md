# 01. Longest Common Prefix

**Difficulty:** Easy · **LeetCode:** [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix)

## What the Problem Asks
Given an array of strings `strs`, find the longest string that is a prefix of **every** string in `strs`. Return `""` if there is no common prefix.

---

## Approach 1 — Shortest-Word Horizontal Prefix Trimming (`soln-1.py`)

### Thinking Toward This Approach
- Any common prefix **cannot be longer than the shortest word** in the list.
- Instead of guessing or starting with an arbitrarily long first word, pick the shortest word as our initial candidate `prefix`.
- Then scan every word and **shrink `prefix` from the right** until it matches the start of that word. Once `prefix` becomes empty, we can stop immediately.

### How It Solves the Problem
1. Find the shortest string in `strs` and assign it to `prefix`.
2. For each `word` in `strs`:
   - If `word` or `prefix` is empty, return `""`.
   - Compare `word[:trim_len]` against `prefix`. While they differ, decrement `trim_len` by `1` and slice `prefix = prefix[:trim_len]`.
3. Return `prefix`.

```text
strs = ["flower", "flow", "flight"]
shortest = "flow"  →  candidate prefix = "flow"

word = "flower": "flow" == "flow"  → keep "flow"
word = "flow":   "flow" == "flow"  → keep "flow"
word = "flight": "flig" != "flow"  → trim to "flo"
                 "fli"  != "flo"   → trim to "fl"
                 "fl"   == "fl"    → keep "fl"  ✅
```

### Complexity
- **Time Complexity:** `O(n * m)` where `n = len(strs)` and `m` is the length of the shortest word (up to max string length).
  - *Why:* Finding the shortest word checks `n` lengths (`O(n)`). In the second loop, we scan `n` words and compare/slice up to `m` characters. Note that `trim_len` only ever shrinks across the whole run (at most `m` shrinks total), and each check slices up to `m` characters across `n` words → `O(n * m)` worst case (e.g., when all strings are identical).
- **Space Complexity:** `O(m)` auxiliary space.
  - *Why:* `prefix` and string slices like `word[:trim_len]` and `prefix[:trim_len]` create strings of length at most `m`.

---

## Approach 2 — Lexicographical Sort and Boundary Prefix Scan (`soln-2.py`)

### Thinking Toward This Approach
- If we sort strings alphabetically (lexicographically), strings that share the same starting characters group together.
- The **two strings most different from each other** must land at the very front (`strs[0]`) and very back (`strs[-1]`).
- Any prefix shared by `first` and `last` **must** also be shared by every string trapped in between them. So we only ever need to compare **two strings**!

### How It Solves the Problem
1. Handle empty input (`if not strs: return ""`).
2. Sort `strs` in-place (`strs.sort()`).
3. Take `first = strs[0]` and `last = strs[-1]`.
4. Advance `prefix_len` while characters at `first[prefix_len]` and `last[prefix_len]` match; break on the first mismatch.
5. Return `first[:prefix_len]`.

```text
unsorted: ["flower", "flow", "flight"]
sorted:   ["flight", "flow", "flower"]
             ▲                  ▲
           first               last

Compare only first & last:
  index 0: 'f' == 'f'
  index 1: 'l' == 'l'
  index 2: 'i' != 'o'  → stop, answer = "fl" ✅
```

### Complexity
- **Time Complexity:** `O(n * m * log n)` where `n = len(strs)` and `m` is the average/max string length.
  - *Why:* Sorting `n` strings makes `O(n log n)` string comparisons, and each string comparison takes up to `O(m)` character checks. The final scan between `first` and `last` is only `O(m)`, so sorting dominates.
- **Space Complexity:** `O(1)` auxiliary space beyond the input list (excluding sorting internals, which take up to `O(n)` in Python's Timsort).
  - *Why:* Only two string references (`first`, `last`) and an integer counter `prefix_len` are created; `first[:prefix_len]` is the output string.
