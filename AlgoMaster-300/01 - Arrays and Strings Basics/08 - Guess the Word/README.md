# 08. Guess the Word

**Difficulty:** Hard · **LeetCode:** [#843 — Guess the Word](https://leetcode.com/problems/guess-the-word)

## What the Problem Asks
You are given a list of distinct 6-letter `words` (one of which is the secret word) and an interactive API `master.guess(word)` that returns how many exact-position character matches (`0` to `6`) `word` shares with the secret. Find the secret word within the allowed guesses.

---

## Approach 1 — Minimax Candidate Filtering (`soln-1.py`)

### Thinking Toward This Approach
- After guessing `guess_word` and getting back `k = master.guess(guess_word)`, **the secret word MUST have exact match count `k` with `guess_word`**! Any word with a different match count can be eliminated immediately.
- **Why not pick a random word?** In a dense list (like `"aaaaaa"`, `"aaaaab"`, `"aaaaac"`, ...), a bad guess can leave almost all candidates alive (`0` matches eliminates very few words).
- **Minimax idea:** For every candidate `cand` in our remaining `pool`, simulate grouping all other words into 7 buckets (`0..6` matches). The **largest bucket** (`worst_bucket = max(buckets)`) is the worst-case number of words left after guessing `cand`. Pick the `cand` that **minimizes this worst-case bucket**!

### How It Solves the Problem
1. Helper `check(a, b)` counts how many of the 6 positions match (`a[i] == b[i]`).
2. Helper `pick_best_guess(pool)`:
   - For each `cand` in `pool`, fill `buckets[0..6]` with counts of `check(cand, other)`.
   - Pick the `cand` with the smallest `max(buckets)`.
3. Start with `candidates = words[:]`. While `candidates` is non-empty:
   - Pick `guess_word = pick_best_guess(candidates)`.
   - Call `k = master.guess(guess_word)`. If `k == 6`, return immediately!
   - Filter `candidates` down to `[w for w in candidates if check(w, guess_word) == k and w != guess_word]`.

```text
Remaining pool (size m):
  cand = "acckzz"  → buckets = [4, 2, 1, 0, 0, 0, 1] → worst_bucket = 4
  cand = "ccbazz"  → buckets = [2, 2, 2, 1, 0, 0, 1] → worst_bucket = 2  ✅ pick!

Call master.guess("ccbazz") → returns k = 2
Keep ONLY words whose exact match count with "ccbazz" is 2!
```

### Complexity
- **Time Complexity:** `O(g * m^2)` where `g` is the number of guesses made and `m` is the remaining candidate pool size at each step (at most `len(words)`).
  - *Why:* Each round compares every candidate `cand` against every other word `other` (`m * m` calls to 6-character `check`), then filters `m` words.
- **Space Complexity:** `O(m)` auxiliary space.
  - *Why:* Storing the filtered `candidates` list and the fixed 7-element `buckets` array takes at most `O(m)` space.
