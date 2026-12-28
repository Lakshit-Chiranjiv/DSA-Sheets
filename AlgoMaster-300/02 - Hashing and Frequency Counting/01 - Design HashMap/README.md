# 01. Design HashMap

**Difficulty:** Easy · **LeetCode:** [#706 — Design HashMap](https://leetcode.com/problems/design-hashmap)

## What the Problem Asks
Design a HashMap without using any built-in hash table libraries, supporting:
- `put(key, value)`: insert `(key, value)` or update `value` if `key` exists.
- `get(key)`: return mapped `value`, or `-1` if not found.
- `remove(key)`: delete `key` and its mapped value if present.

---

## Approach 1 — Parallel List Linear Scan (`soln-1.py`)

### Thinking Toward This Approach
- The simplest way to map `key → value` without a hash table is keeping two aligned lists: `self.keys` and `self.values` at the same index `i`.
- On `remove`, setting `self.values[i] = -1` acts as a tombstone so `get` returns `-1` without shifting elements in `keys`/`values`.

### How It Solves the Problem
1. `put(key, value)`: scan `self.keys`. If found, overwrite `self.values[i] = value`; otherwise append to both `keys` and `values`.
2. `get(key)`: scan `self.keys`. If found, return `self.values[i]`; otherwise `-1`.
3. `remove(key)`: scan `self.keys`. If found, set `self.values[i] = -1`.

### Complexity
- **Time Complexity:** `O(n)` per `put`, `get`, and `remove`, where `n` is the number of unique keys inserted.
  - *Why:* Every operation scans linearly through `self.keys`.
- **Space Complexity:** `O(n)` auxiliary space.
  - *Why:* `keys` and `values` each store one entry per distinct inserted key.

---

## Approach 2 — Separate Chaining Bucket HashMap (`soln-2.py`)

### Thinking Toward This Approach
- Scanning all `n` keys every time is slow. Instead, split the key space across `size = 1009` buckets (a prime number helps spread keys evenly).
- Hash any integer key with `idx = key % 1009` so each operation only searches one tiny bucket instead of all keys!
- Since two different keys can land in the same bucket (a **collision**), each bucket holds a list of `[key, value]` pairs (**separate chaining**).

### How It Solves the Problem
1. Initialize `self.size = 1009` and `self.mp = [[] for _ in range(1009)]`.
2. `put(key, value)`: compute `idx = key % 1009`. Scan `self.mp[idx]`; if `pair[0] == key`, update `pair[1] = value`, else append `[key, value]`.
3. `get(key)`: scan `self.mp[key % 1009]`; return `v` if `k == key`, else `-1`.
4. `remove(key)`: scan `self.mp[key % 1009]`; `bucket.pop(i)` if `k == key`.

```text
size = 1009
put(1010, 42)  →  1010 % 1009 = 1  →  mp[1] = [[1010, 42]]
put(1, 99)     →     1 % 1009 = 1  →  mp[1] = [[1010, 42], [1, 99]]  (chaining!)
get(1)         →  only checks mp[1] → 99 ✅
```

### Complexity
- **Time Complexity:** `O(1)` average per operation; `O(n)` worst case.
  - *Why:* With `1009` buckets and well-distributed keys, each bucket holds `n / 1009` entries on average (`O(1)`). In the pathological worst case where every key has the same remainder mod `1009`, all `n` keys sit in one bucket (`O(n)`).
- **Space Complexity:** `O(n + m)` where `n` is the number of stored entries and `m = 1009` is the fixed number of buckets.
  - *Why:* We allocate `m` bucket lists up front plus `n` `[key, value]` pairs.
