# 09. Isomorphic Strings

**Difficulty:** Easy · **LeetCode:** [#205 — Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings)

## What the Problem Asks
Two strings `s` and `t` of equal length are **isomorphic** if characters in `s` can be replaced to get `t`, with **no two characters mapping to the same character** (a strict 1-to-1 bijection; a character may map to itself).

---

## Approach 1 — Bidirectional Character Hash Maps (`soln-1.py`)

### Thinking Toward This Approach
- Checking only `s → t` is **not enough**: `"ab"` vs `"aa"` would map `a → a` and `b → a` (two characters colliding onto `'a'`).
- We must enforce **both directions** (`s_to_t` AND `t_to_s`) so every pair `(ch_s, ch_t)` is strictly 1-to-1:
  - If neither character has been seen yet, pair them in both maps.
  - Otherwise, both maps must already agree (`s_to_t.get(ch_s) == ch_t` and `t_to_s.get(ch_t) == ch_s`).

### How It Solves the Problem
1. Initialize `s_to_t = {}` and `t_to_s = {}`.
2. For `i` from `0` to `len(s) - 1`:
   - Let `ch_s = s[i]`, `ch_t = t[i]`.
   - If `ch_s not in s_to_t and ch_t not in t_to_s`: set `s_to_t[ch_s] = ch_t` and `t_to_s[ch_t] = ch_s`.
   - Else if `s_to_t.get(ch_s) != ch_t or t_to_s.get(ch_t) != ch_s`: return `False`.
3. Return `True`.

```text
s = "paper", t = "title"
p ↔ t, a ↔ i, p ↔ t (ok!), e ↔ l, r ↔ e  → True ✅

s = "foo", t = "bar"
f ↔ b, o ↔ a, then o vs r: s_to_t['o'] == 'a' != 'r' → False ❌
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(s)` — single pass comparing index-by-index with `O(1)` dictionary lookups.
- **Space Complexity:** `O(k)` where `k` is the number of distinct characters in `s` and `t`.
