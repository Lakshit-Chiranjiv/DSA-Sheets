# 05. Ransom Note

**Difficulty:** Easy · **LeetCode:** [#383 — Ransom Note](https://leetcode.com/problems/ransom-note)

## What the Problem Asks
Given strings `ransomNote` and `magazine`, return `True` if `ransomNote` can be built using letters from `magazine` (each letter in `magazine` can only be used once).

---

## Approach 1 — Dual Frequency Hash Maps (`soln-1.py`)

### Thinking Toward This Approach
- Order doesn't matter — only **supply vs demand** for each letter.
- Count how many copies of each letter we **need** (`note_counts`), count how many copies we **have** (`mag_counts`), and check that `have >= need` for every letter in `note_counts`.

### How It Solves the Problem
1. Count character frequencies of `ransomNote` into `note_counts`.
2. Count character frequencies of `magazine` into `mag_counts`.
3. For each `(ch, needed)` in `note_counts`: if `mag_counts.get(ch, 0) < needed`, return `False`.
4. Return `True`.

### Complexity
- **Time Complexity:** `O(n + m)` where `n = len(ransomNote)` and `m = len(magazine)`.
  - *Why:* One pass over `ransomNote` (`O(n)`), one pass over `magazine` (`O(m)`), and up to `O(min(n, k))` checks over unique characters.
- **Space Complexity:** `O(k)` where `k` is the number of distinct characters (at most 26 for lowercase English letters, so effectively `O(1)`).

---

## Approach 2 — Single-Map Inventory Decrement (`soln-2.py`)

### Thinking Toward This Approach
- Instead of building two separate dictionaries, treat `magazine` as a **store inventory** (`available`) and simply **spend 1 letter at a time** while scanning `ransomNote`!
- The instant a letter hits `0` (out of stock), return `False` immediately.

### How It Solves the Problem
1. Count characters in `magazine` into `available`.
2. For each `ch` in `ransomNote`:
   - If `available.get(ch, 0) == 0`: return `False`.
   - Decrement `available[ch] -= 1`.
3. Return `True`.

```text
magazine = "aab"   → available = {'a': 2, 'b': 1}
ransomNote = "aa"  → 'a': 2→1 ✓, 'a': 1→0 ✓  → True ✅
```

### Complexity
- **Time Complexity:** `O(n + m)` where `n = len(ransomNote)` and `m = len(magazine)`.
  - *Why:* Builds `available` in `O(m)` and spends letters in at most `O(n)` (stopping early on missing letters).
- **Space Complexity:** `O(k)` (at most 26 distinct lowercase letters) for the single `available` dictionary.
