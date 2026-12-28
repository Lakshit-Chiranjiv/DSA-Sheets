# 06. Maximum Number of Balloons

**Difficulty:** Easy · **LeetCode:** [#1189 — Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons)

## What the Problem Asks
Given a string `text`, return the **maximum number of copies** of `"balloon"` you can form using each character in `text` at most once.

---

## Approach 1 — Character Frequency Bottleneck (`soln-1.py`)

### Thinking Toward This Approach
- Building 1 copy of `"balloon"` requires: `1 'b'`, `1 'a'`, **`2 'l'`s**, **`2 'o'`s**, and `1 'n'`.
- Because `'l'` and `'o'` are used twice per word, their usable capacity is `count('l') // 2` and `count('o') // 2`.
- The total number of full `"balloon"` words is limited by the **bottleneck** (minimum) across these 5 ingredients.

### How It Solves the Problem
1. Count all character frequencies in `text` into `counts`.
2. Return `min(counts.get('b', 0), counts.get('a', 0), counts.get('l', 0) // 2, counts.get('o', 0) // 2, counts.get('n', 0))`.

### Complexity
- **Time Complexity:** `O(n)` where `n = len(text)` (single scan + constant-time `min` over 5 numbers).
- **Space Complexity:** `O(k)` where `k` is the number of distinct characters in `text`.

---

## Approach 2 — Filtered Target-Letter Counts (`soln-2.py`)

### Thinking Toward This Approach
- Letters not in `"balloon"` (`x`, `z`, `q`, ...) are completely irrelevant!
- Pre-initialize a dictionary with only the **5 target keys** `{'b': 0, 'a': 0, 'l': 0, 'o': 0, 'n': 0}` and ignore everything else. That guarantees strict `O(1)` space even on huge alphabets.

### How It Solves the Problem
1. Initialize `balloon_counts = {"b": 0, "a": 0, "l": 0, "o": 0, "n": 0}`.
2. For each `ch` in `text`: if `ch in balloon_counts`, increment `balloon_counts[ch] += 1`.
3. Divide `balloon_counts["l"] //= 2` and `balloon_counts["o"] //= 2`.
4. Return `min(balloon_counts.values())`.

```text
text = "loonbalxballpoon"
b: 2, a: 2, l: 4 (//2 = 2), o: 4 (//2 = 2), n: 2
min(2, 2, 2, 2, 2) = 2 ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(text)` — single pass checking `O(1)` membership.
- **Space Complexity:** `O(1)` — dictionary always holds exactly 5 keys.
