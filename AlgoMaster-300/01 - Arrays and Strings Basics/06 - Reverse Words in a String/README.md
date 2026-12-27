# 06. Reverse Words in a String

**Difficulty:** Medium · **LeetCode:** [#151 — Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string)

## What the Problem Asks
Given a string `s`, return a string of the words in **reverse order**, joined by a **single space** (trimming any leading, trailing, or extra spaces between words).

---

## Approach 1 — Front-Prepending Word Scan (`soln-1.py`)

### Thinking Toward This Approach
- Scan `s` from left to right and collect non-space characters into `word`.
- Whenever a space finishes a `word`, **stick it onto the front of `result`** (`word + " " + result`) instead of the back — automatically reversing the word order!
- Don't forget to flush the last `word` after the loop if `s` doesn't end with a space.

### How It Solves the Problem
1. Keep `result = ""` and `word = ""`.
2. For each `char` in `s`:
   - If `char != " "`: append `char` to `word`.
   - Else if `word` is non-empty: prepend `word` in front of `result` (with `" "` if `result` isn't empty) and reset `word = ""`.
3. After the loop, if `word` is non-empty, prepend it onto `result` too.
4. Return `result`.

```text
s = "  hello   world  "
"hello" → result = "hello"
"world" → result = "world" + " " + "hello" = "world hello" ✅
```

### Complexity
- **Time Complexity:** `O(n^2)` in the worst case, where `n = len(s)`.
  - *Why:* Strings in Python are immutable. Rebuilding `result = word + " " + result` copies all previously accumulated characters on every word (e.g., many short words → `1 + 2 + ... + k` character copies, up to `O(n^2)`).
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* `word` and `result` store up to `n` characters from `s`.

---

## Approach 2 — Word-List Collection and Reverse Join (`soln-2.py`)

### Thinking Toward This Approach
- Why pay `O(n^2)` to re-copy `result` on every word?
- Instead, **collect completed words into a list `words`** in `O(1)` amortized per append, then walk `words` backward into `reversed_parts` and join **once** at the very end!

### How It Solves the Problem
1. Scan `s` character-by-character to push each non-empty `word` into `words` (plus a final check after the loop).
2. Loop `idx` from `len(words) - 1` down to `0`:
   - Append `" "` first if `reversed_parts` isn't empty, then append `words[idx]`.
3. Return `"".join(reversed_parts)`.

```text
s = "  the sky   is blue  "
words          = ["the", "sky", "is", "blue"]
reversed_parts = ["blue", " ", "is", " ", "sky", " ", "the"]
join           = "blue is sky the" ✅
```

### Complexity
- **Time Complexity:** `O(n)` where `n = len(s)`.
  - *Why:* Scanning `s` visits each of the `n` characters once (`O(n)`), reversing into `reversed_parts` appends each word once (`O(n)` total characters), and `"".join(...)` builds the output string in a single `O(n)` pass.
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* `words`, `reversed_parts`, and the final joined string together store at most `O(n)` characters.
