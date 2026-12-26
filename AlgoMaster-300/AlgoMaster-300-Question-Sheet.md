# AlgoMaster 300 — Question Sheet Snapshot

> **Source:** https://algomaster.io/practice/dsa-patterns  
> **Snapshot Date:** 2026-12-22  
> **Sheet:** AlgoMaster 300 (default tab)  
> **Totals:** 37 sections · 300 questions (**48 Easy** · **196 Medium** · **56 Hard**)  
> **Note:** Saved offline as a permanent snapshot because the site periodically reorganizes sections and questions.

---

## Sections Index

| # | Section | Count | Learn Guide |
|---:|---|---:|---|
| 1 | [Arrays and Strings Basics](#1-arrays-and-strings-basics) | 8 | [Guide](https://algomaster.io/learn/dsa/arrays-introduction) |
| 2 | [Hashing and Frequency Counting](#2-hashing-and-frequency-counting) | 12 | [Guide](https://algomaster.io/learn/dsa/hash-tables-introduction) |
| 3 | [Sorting](#3-sorting) | 2 | [Guide](https://algomaster.io/learn/dsa/sorting-introduction) |
| 4 | [Two Pointers](#4-two-pointers) | 10 | [Guide](https://algomaster.io/learn/dsa/two-pointers-introduction) |
| 5 | [Sliding Window](#5-sliding-window) | 10 | [Guide](https://algomaster.io/learn/dsa/sliding-window-introduction) |
| 6 | [Prefix Sum](#6-prefix-sum) | 6 | [Guide](https://algomaster.io/learn/dsa/prefix-sum-introduction) |
| 7 | [Kadane's Algorithm](#7-kadanes-algorithm) | 6 | [Guide](https://algomaster.io/learn/dsa/kadane-s-algorithm-introduction) |
| 8 | [Binary Search](#8-binary-search) | 10 | [Guide](https://algomaster.io/learn/dsa/binary-search-introduction) |
| 9 | [Cyclic Sort](#9-cyclic-sort) | 1 | [Guide](https://algomaster.io/learn/dsa/cyclic-sort) |
| 10 | [Bit Manipulation](#10-bit-manipulation) | 7 | [Guide](https://algomaster.io/learn/dsa/bit-manipulation-introduction) |
| 11 | [Matrix](#11-matrix) | 4 | [Guide](https://algomaster.io/learn/dsa/matrix-introduction) |
| 12 | [Linked List](#12-linked-list) | 18 | [Guide](https://algomaster.io/learn/dsa/linked-list-introduction) |
| 13 | [Stacks](#13-stacks) | 16 | [Guide](https://algomaster.io/learn/dsa/stack-introduction) |
| 14 | [Queues](#14-queues) | 6 | [Guide](https://algomaster.io/learn/dsa/queue-introduction) |
| 15 | [Backtracking](#15-backtracking) | 9 | [Guide](https://algomaster.io/learn/dsa/backtracking-introduction) |
| 16 | [Divide and Conquer](#16-divide-and-conquer) | 3 | [Guide](https://algomaster.io/learn/dsa/divide-and-conquer-introduction) |
| 17 | [Binary Tree](#17-binary-tree) | 39 | [Guide](https://algomaster.io/learn/dsa/binary-tree-introduction) |
| 18 | [Tries](#18-tries) | 6 | [Guide](https://algomaster.io/learn/dsa/tries-introduction) |
| 19 | [Heaps and Priority Queues](#19-heaps-and-priority-queues) | 17 | [Guide](https://algomaster.io/learn/dsa/heaps-introduction) |
| 20 | [Intervals](#20-intervals) | 5 | [Guide](https://algomaster.io/learn/dsa/intervals-introduction) |
| 21 | [Greedy](#21-greedy) | 5 | [Guide](https://algomaster.io/learn/dsa/greedy-introduction) |
| 22 | [Data Structure Design](#22-data-structure-design) | 8 | — |
| 23 | [Graphs I: Traversal](#23-graphs-i-traversal) | 15 | [Guide](https://algomaster.io/learn/dsa/graphs-introduction) |
| 24 | [Graphs II: Paths and Connectivity](#24-graphs-ii-paths-and-connectivity) | 14 | [Guide](https://algomaster.io/learn/dsa/topological-sort-introduction) |
| 25 | [Graphs III: Advanced](#25-graphs-iii-advanced) | 2 | [Guide](https://algomaster.io/learn/dsa/euler-and-hamiltonian-paths) |
| 26 | [DP Foundations and 1-D DP](#26-dp-foundations-and-1-d-dp) | 6 | [Guide](https://algomaster.io/learn/dsa/dp-introduction) |
| 27 | [Knapsack](#27-knapsack) | 6 | [Guide](https://algomaster.io/learn/dsa/01-knapsack-dp-introduction) |
| 28 | [State Machine DP](#28-state-machine-dp) | 2 | [Guide](https://algomaster.io/learn/dsa/state-machine-dp-introduction) |
| 29 | [Longest Increasing Subsequence](#29-longest-increasing-subsequence) | 3 | — |
| 30 | [String DP](#30-string-dp) | 6 | [Guide](https://algomaster.io/learn/dsa/string-dp-introduction) |
| 31 | [Grid DP](#31-grid-dp) | 7 | [Guide](https://algomaster.io/learn/dsa/2d-grid-dp-introduction) |
| 32 | [Interval and Partition DP](#32-interval-and-partition-dp) | 4 | — |
| 33 | [Advanced DP](#33-advanced-dp) | 14 | [Guide](https://algomaster.io/learn/dsa/tree-graph-dp-introduction) |
| 34 | [Math and Geometry](#34-math-and-geometry) | 6 | [Guide](https://algomaster.io/learn/dsa/modular-arithmetic) |
| 35 | [String Matching](#35-string-matching) | 3 | [Guide](https://algomaster.io/learn/dsa/introduction-to-pattern-matching) |
| 36 | [Advanced Data Structures](#36-advanced-data-structures) | 2 | [Guide](https://algomaster.io/learn/dsa/avl-tree) |
| 37 | [Advanced Algorithms](#37-advanced-algorithms) | 2 | [Guide](https://algomaster.io/learn/dsa/line-sweep) |

---

## 1. Arrays and Strings Basics
*8 questions · Learn: https://algomaster.io/learn/dsa/arrays-introduction*

### Traversal and Counting
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Common Prefix | Easy | 5/5 | https://leetcode.com/problems/longest-common-prefix |
| [ ] | Number of Zero-Filled Subarrays | Medium | 1/5 | https://leetcode.com/problems/number-of-zero-filled-subarrays |

### In-place Rearrangement
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Rotate Array | Medium | 4/5 | https://leetcode.com/problems/rotate-array |
| [ ] | Increasing Triplet Subsequence | Medium | 3/5 | https://leetcode.com/problems/increasing-triplet-subsequence |

### Majority Voting (Boyer-Moore)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Majority Element | Easy | 5/5 | https://leetcode.com/problems/majority-element |

### Simulation and String Building
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Reverse Words in a String | Medium | 4/5 | https://leetcode.com/problems/reverse-words-in-a-string |
| [ ] | Zigzag Conversion | Medium | 5/5 | https://leetcode.com/problems/zigzag-conversion |
| [ ] | Guess the Word | Hard | 4/5 | https://leetcode.com/problems/guess-the-word |

---

## 2. Hashing and Frequency Counting
*12 questions · Learn: https://algomaster.io/learn/dsa/hash-tables-introduction*

### Implementation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Design HashMap | Easy | 4/5 | https://leetcode.com/problems/design-hashmap |

### Lookup and Complement
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Contains Duplicate II | Easy | 4/5 | https://leetcode.com/problems/contains-duplicate-ii |
| [ ] | Longest Consecutive Sequence | Medium | 5/5 | https://leetcode.com/problems/longest-consecutive-sequence |
| [ ] | Valid Sudoku | Medium | 4/5 | https://leetcode.com/problems/valid-sudoku |

### Frequency Counting
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Ransom Note | Easy | 3/5 | https://leetcode.com/problems/ransom-note |
| [ ] | Maximum Number of Balloons | Easy | 1/5 | https://leetcode.com/problems/maximum-number-of-balloons |
| [ ] | Number of Good Pairs | Easy | 3/5 | https://leetcode.com/problems/number-of-good-pairs |
| [ ] | Number of Good Ways to Split a String | Medium | 1/5 | https://leetcode.com/problems/number-of-good-ways-to-split-a-string |

### Canonical Keys and Bijection
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Isomorphic Strings | Easy | 4/5 | https://leetcode.com/problems/isomorphic-strings |
| [ ] | Group Anagrams | Medium | 5/5 | https://leetcode.com/problems/group-anagrams |

### Hashing in Practice
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Encode and Decode TinyURL | Medium | 3/5 | https://leetcode.com/problems/encode-and-decode-tinyurl |
| [ ] | Number of Matching Subsequences | Medium | 3/5 | https://leetcode.com/problems/number-of-matching-subsequences |

---

## 3. Sorting
*2 questions · Learn: https://algomaster.io/learn/dsa/sorting-introduction*

### Counting and Bucketing
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Sort Characters By Frequency | Medium | 3/5 | https://leetcode.com/problems/sort-characters-by-frequency |
| [ ] | Maximum Gap | Medium | 2/5 | https://leetcode.com/problems/maximum-gap |

---

## 4. Two Pointers
*10 questions · Learn: https://algomaster.io/learn/dsa/two-pointers-introduction*

### Converging (Opposite Ends)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Valid Palindrome | Easy | 5/5 | https://leetcode.com/problems/valid-palindrome |
| [ ] | Two Sum II - Input Array Is Sorted | Medium | 4/5 | https://leetcode.com/problems/two-sum-ii-input-array-is-sorted |
| [ ] | Container With Most Water | Medium | 5/5 | https://leetcode.com/problems/container-with-most-water |
| [ ] | 3Sum | Medium | 5/5 | https://leetcode.com/problems/3Sum |
| [ ] | Trapping Rain Water | Hard | 5/5 | https://leetcode.com/problems/trapping-rain-water |

### Read/Write (In-place Partitioning)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Move Zeroes | Easy | 5/5 | https://leetcode.com/problems/move-zeroes |
| [ ] | Remove Duplicates from Sorted Array | Easy | 5/5 | https://leetcode.com/problems/remove-duplicates-from-sorted-array |
| [ ] | Sort Colors | Medium | 4/5 | https://leetcode.com/problems/sort-colors |

### Two Sequences (Parallel Pointers)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Merge Sorted Array | Easy | 5/5 | https://leetcode.com/problems/merge-sorted-array |
| [ ] | Is Subsequence | Easy | 4/5 | https://leetcode.com/problems/is-subsequence |

---

## 5. Sliding Window
*10 questions · Learn: https://algomaster.io/learn/dsa/sliding-window-introduction*

### Fixed Size
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Maximum Average Subarray I | Easy | 4/5 | https://leetcode.com/problems/maximum-average-subarray-i |
| [ ] | Maximum Sum of Distinct Subarrays With Length K | Medium | 3/5 | https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k |
| [ ] | Find All Anagrams in a String | Medium | 4/5 | https://leetcode.com/problems/find-all-anagrams-in-a-string |
| [ ] | Permutation in String | Medium | 4/5 | https://leetcode.com/problems/permutation-in-string |
| [ ] | Substring with Concatenation of All Words | Hard | 3/5 | https://leetcode.com/problems/substring-with-concatenation-of-all-words |

### Variable Size: Longest Window
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Substring Without Repeating Characters | Medium | 5/5 | https://leetcode.com/problems/longest-substring-without-repeating-characters |
| [ ] | Longest Repeating Character Replacement | Medium | 4/5 | https://leetcode.com/problems/longest-repeating-character-replacement |
| [ ] | Max Consecutive Ones III | Medium | 4/5 | https://leetcode.com/problems/max-consecutive-ones-iii |

### Variable Size: Shortest Window
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Minimum Size Subarray Sum | Medium | 4/5 | https://leetcode.com/problems/minimum-size-subarray-sum |
| [ ] | Minimum Window Substring | Hard | 4/5 | https://leetcode.com/problems/minimum-window-substring |

---

## 6. Prefix Sum
*6 questions · Learn: https://algomaster.io/learn/dsa/prefix-sum-introduction*

### Basic Prefix Sum
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Range Sum Query - Immutable | Easy | 3/5 | https://leetcode.com/problems/range-sum-query-immutable |
| [ ] | Product of Array Except Self | Medium | 4/5 | https://leetcode.com/problems/product-of-array-except-self |

### Prefix Sum + Hash Map
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Subarray Sum Equals K | Medium | 5/5 | https://leetcode.com/problems/subarray-sum-equals-k |
| [ ] | Contiguous Array | Medium | 4/5 | https://leetcode.com/problems/contiguous-array |
| [ ] | Subarray Sums Divisible by K | Medium | 4/5 | https://leetcode.com/problems/subarray-sums-divisible-by-k |
| [ ] | Continuous Subarray Sum | Medium | 3/5 | https://leetcode.com/problems/continuous-subarray-sum |

---

## 7. Kadane's Algorithm
*6 questions · Learn: https://algomaster.io/learn/dsa/kadane-s-algorithm-introduction*

### Classic Kadane
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Best Time to Buy and Sell Stock | Easy | 5/5 | https://leetcode.com/problems/best-time-to-buy-and-sell-stock |
| [ ] | Maximum Subarray | Medium | 5/5 | https://leetcode.com/problems/maximum-subarray |
| [ ] | Best Time to Buy and Sell Stock II | Medium | 4/5 | https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii |
| [ ] | Best Sightseeing Pair | Medium | 1/5 | https://leetcode.com/problems/best-sightseeing-pair |

### Kadane Variants
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Maximum Product Subarray | Medium | 4/5 | https://leetcode.com/problems/maximum-product-subarray |
| [ ] | Maximum Sum Circular Subarray | Medium | 3/5 | https://leetcode.com/problems/maximum-sum-circular-subarray |

---

## 8. Binary Search
*10 questions · Learn: https://algomaster.io/learn/dsa/binary-search-introduction*

### Standard Binary Search
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Search Insert Position | Easy | 4/5 | https://leetcode.com/problems/search-insert-position |
| [ ] | Find First and Last Position of Element in Sorted Array | Medium | 4/5 | https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array |

### Modified Binary Search
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Search in Rotated Sorted Array | Medium | 4/5 | https://leetcode.com/problems/search-in-rotated-sorted-array |
| [ ] | Find Minimum in Rotated Sorted Array | Medium | 3/5 | https://leetcode.com/problems/find-minimum-in-rotated-sorted-array |
| [ ] | Find Peak Element | Medium | 5/5 | https://leetcode.com/problems/find-peak-element |
| [ ] | Find in Mountain Array | Hard | 3/5 | https://leetcode.com/problems/find-in-mountain-array |

### Binary Search on Answer
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Koko Eating Bananas | Medium | 5/5 | https://leetcode.com/problems/koko-eating-bananas |

### Binary Search on Matrix
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Search a 2D Matrix | Medium | 4/5 | https://leetcode.com/problems/search-a-2d-matrix |

### Binary Search Advanced
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Random Pick with Weight | Medium | 5/5 | https://leetcode.com/problems/random-pick-with-weight |
| [ ] | Median of Two Sorted Arrays | Hard | 5/5 | https://leetcode.com/problems/median-of-two-sorted-arrays |

---

## 9. Cyclic Sort
*1 question · Learn: https://algomaster.io/learn/dsa/cyclic-sort*

| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | First Missing Positive | Hard | 4/5 | https://leetcode.com/problems/first-missing-positive |

---

## 10. Bit Manipulation
*7 questions · Learn: https://algomaster.io/learn/dsa/bit-manipulation-introduction*

### XOR Tricks
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Single Number | Easy | 4/5 | https://leetcode.com/problems/single-number |
| [ ] | Single Number III | Medium | 2/5 | https://leetcode.com/problems/single-number-iii |

### Bit Counting
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Number of 1 Bits | Easy | 3/5 | https://leetcode.com/problems/number-of-1-bits |
| [ ] | Counting Bits | Easy | 3/5 | https://leetcode.com/problems/counting-bits |

### Bit Masking
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Reverse Bits | Easy | 3/5 | https://leetcode.com/problems/reverse-bits |
| [ ] | Bitwise AND of Numbers Range | Medium | 2/5 | https://leetcode.com/problems/bitwise-and-of-numbers-range |
| [ ] | Sum of Two Integers | Medium | 3/5 | https://leetcode.com/problems/sum-of-two-integers |

---

## 11. Matrix
*4 questions · Learn: https://algomaster.io/learn/dsa/matrix-introduction*

### Matrix Traversal
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Spiral Matrix | Medium | 5/5 | https://leetcode.com/problems/spiral-matrix |

### Matrix Transformation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Rotate Image | Medium | 5/5 | https://leetcode.com/problems/rotate-image |
| [ ] | Set Matrix Zeroes | Medium | 4/5 | https://leetcode.com/problems/set-matrix-zeroes |
| [ ] | Game of Life | Medium | 3/5 | https://leetcode.com/problems/game-of-life |

---

## 12. Linked List
*18 questions · Learn: https://algomaster.io/learn/dsa/linked-list-introduction*

### Implementation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Design Linked List | Medium | 3/5 | https://leetcode.com/problems/design-linked-list |

### Pointer Rewiring and Dummy Node
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Remove Duplicates from Sorted List II | Medium | 3/5 | https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii |
| [ ] | Partition List | Medium | 3/5 | https://leetcode.com/problems/partition-list |
| [ ] | Swap Nodes in Pairs | Medium | 3/5 | https://leetcode.com/problems/swap-nodes-in-pairs |
| [ ] | Rotate List | Medium | 4/5 | https://leetcode.com/problems/rotate-list |
| [ ] | Flatten a Multilevel Doubly Linked List | Medium | 5/5 | https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list |
| [ ] | Copy List with Random Pointer | Medium | 4/5 | https://leetcode.com/problems/copy-list-with-random-pointer |

### Merging and List Arithmetic
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Merge Two Sorted Lists | Easy | 5/5 | https://leetcode.com/problems/merge-two-sorted-lists |
| [ ] | Intersection of Two Linked Lists | Easy | 3/5 | https://leetcode.com/problems/intersection-of-two-linked-lists |
| [ ] | Add Two Numbers | Medium | 5/5 | https://leetcode.com/problems/add-two-numbers |

### Fast and Slow Pointers
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Middle of the Linked List | Easy | 4/5 | https://leetcode.com/problems/middle-of-the-linked-list |
| [ ] | Happy Number | Easy | 4/5 | https://leetcode.com/problems/happy-number |
| [ ] | Linked List Cycle II | Medium | 3/5 | https://leetcode.com/problems/linked-list-cycle-ii |
| [ ] | Remove Nth Node From End of List | Medium | 4/5 | https://leetcode.com/problems/remove-nth-node-from-end-of-list |

### In-place Reversal
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Reverse Linked List | Easy | 4/5 | https://leetcode.com/problems/reverse-linked-list |
| [ ] | Palindrome Linked List | Easy | 4/5 | https://leetcode.com/problems/palindrome-linked-list |
| [ ] | Reverse Linked List II | Medium | 4/5 | https://leetcode.com/problems/reverse-linked-list-ii |
| [ ] | Reverse Nodes in k-Group | Hard | 4/5 | https://leetcode.com/problems/reverse-nodes-in-k-group |

---

## 13. Stacks
*16 questions · Learn: https://algomaster.io/learn/dsa/stack-introduction*

### Matching and Nesting
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Valid Parentheses | Easy | 5/5 | https://leetcode.com/problems/valid-parentheses |
| [ ] | Minimum Add to Make Parentheses Valid | Medium | 4/5 | https://leetcode.com/problems/minimum-add-to-make-parentheses-valid |
| [ ] | Longest Valid Parentheses | Hard | 5/5 | https://leetcode.com/problems/longest-valid-parentheses |

### Cancellation and Simulation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Remove All Adjacent Duplicates In String | Easy | 4/5 | https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string |
| [ ] | Removing Stars From a String | Medium | 1/5 | https://leetcode.com/problems/removing-stars-from-a-string |
| [ ] | Decode String | Medium | 5/5 | https://leetcode.com/problems/decode-string |

### Expression Evaluation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Evaluate Reverse Polish Notation | Medium | 4/5 | https://leetcode.com/problems/evaluate-reverse-polish-notation |
| [ ] | Basic Calculator II | Medium | 5/5 | https://leetcode.com/problems/basic-calculator-ii |

### Stack Design
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Min Stack | Medium | 4/5 | https://leetcode.com/problems/min-stack |

### Monotonic Stack
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Next Greater Element I | Easy | 4/5 | https://leetcode.com/problems/next-greater-element-i |
| [ ] | Daily Temperatures | Medium | 4/5 | https://leetcode.com/problems/daily-temperatures |
| [ ] | Online Stock Span | Medium | 3/5 | https://leetcode.com/problems/online-stock-span |
| [ ] | Remove Duplicate Letters | Medium | 4/5 | https://leetcode.com/problems/remove-duplicate-letters |
| [ ] | 132 Pattern | Medium | 3/5 | https://leetcode.com/problems/132-pattern |
| [ ] | Largest Rectangle in Histogram | Hard | 5/5 | https://leetcode.com/problems/largest-rectangle-in-histogram |
| [ ] | Number of Visible People in a Queue | Hard | 4/5 | https://leetcode.com/problems/number-of-visible-people-in-a-queue |

---

## 14. Queues
*6 questions · Learn: https://algomaster.io/learn/dsa/queue-introduction*

### Queue Simulation and Design
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Number of Recent Calls | Easy | 4/5 | https://leetcode.com/problems/number-of-recent-calls |
| [ ] | Time Needed to Buy Tickets | Easy | 2/5 | https://leetcode.com/problems/time-needed-to-buy-tickets |
| [ ] | Reveal Cards In Increasing Order | Medium | 2/5 | https://leetcode.com/problems/reveal-cards-in-increasing-order |

### Monotonic Deque
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit | Medium | 4/5 | https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit |
| [ ] | Sliding Window Maximum | Hard | 5/5 | https://leetcode.com/problems/sliding-window-maximum |
| [ ] | Max Value of Equation | Hard | 1/5 | https://leetcode.com/problems/max-value-of-equation |

---

## 15. Backtracking
*9 questions · Learn: https://algomaster.io/learn/dsa/backtracking-introduction*

### Recursion Basics
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Pow(x, n) | Medium | 4/5 | https://leetcode.com/problems/powx-n |

### Subsets and Combinations
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Subsets | Medium | 4/5 | https://leetcode.com/problems/subsets |
| [ ] | Combination Sum | Medium | 4/5 | https://leetcode.com/problems/combination-sum |
| [ ] | Combination Sum II | Medium | 3/5 | https://leetcode.com/problems/combination-sum-ii |

### Permutations
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Permutations | Medium | 4/5 | https://leetcode.com/problems/permutations |
| [ ] | Letter Combinations of a Phone Number | Medium | 5/5 | https://leetcode.com/problems/letter-combinations-of-a-phone-number |

### Partitioning and Grid Search
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Generate Parentheses | Medium | 5/5 | https://leetcode.com/problems/generate-parentheses |
| [ ] | Palindrome Partitioning | Medium | 4/5 | https://leetcode.com/problems/palindrome-partitioning |

### Hard Backtracking
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | N-Queens | Hard | 5/5 | https://leetcode.com/problems/n-queens |

---

## 16. Divide and Conquer
*3 questions · Learn: https://algomaster.io/learn/dsa/divide-and-conquer-introduction*

### Merge Sort and Quick Sort
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Sort List | Medium | 3/5 | https://leetcode.com/problems/sort-list |
| [ ] | Kth Largest Element in an Array | Medium | 5/5 | https://leetcode.com/problems/kth-largest-element-in-an-array |

### Divide and Conquer Problems
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Reverse Pairs | Hard | 4/5 | https://leetcode.com/problems/reverse-pairs |

---

## 17. Binary Tree
*39 questions · Learn: https://algomaster.io/learn/dsa/binary-tree-introduction*

### Traversals
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Binary Tree Preorder Traversal | Easy | 2/5 | https://leetcode.com/problems/binary-tree-preorder-traversal |
| [ ] | Binary Tree Inorder Traversal | Easy | 3/5 | https://leetcode.com/problems/binary-tree-inorder-traversal |
| [ ] | Binary Tree Postorder Traversal | Easy | 1/5 | https://leetcode.com/problems/binary-tree-postorder-traversal |

### Top-down DFS (Pass State Down)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Same Tree | Easy | 3/5 | https://leetcode.com/problems/same-tree |
| [ ] | Symmetric Tree | Easy | 4/5 | https://leetcode.com/problems/symmetric-tree |
| [ ] | Binary Tree Paths | Easy | 3/5 | https://leetcode.com/problems/binary-tree-paths |
| [ ] | Maximum Difference Between Node and Ancestor | Medium | 1/5 | https://leetcode.com/problems/maximum-difference-between-node-and-ancestor |
| [ ] | Path Sum III | Medium | 3/5 | https://leetcode.com/problems/path-sum-iii |

### Bottom-up DFS (Return Info Up)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Invert Binary Tree | Easy | 3/5 | https://leetcode.com/problems/invert-binary-tree |
| [ ] | Diameter of Binary Tree | Easy | 4/5 | https://leetcode.com/problems/diameter-of-binary-tree |
| [ ] | Count Complete Tree Nodes | Easy | 2/5 | https://leetcode.com/problems/count-complete-tree-nodes |
| [ ] | Distribute Coins in Binary Tree | Medium | 3/5 | https://leetcode.com/problems/distribute-coins-in-binary-tree |
| [ ] | Find Duplicate Subtrees | Medium | 3/5 | https://leetcode.com/problems/find-duplicate-subtrees |
| [ ] | Delete Nodes And Return Forest | Medium | 3/5 | https://leetcode.com/problems/delete-nodes-and-return-forest |
| [ ] | Flatten Binary Tree to Linked List | Medium | 3/5 | https://leetcode.com/problems/flatten-binary-tree-to-linked-list |
| [ ] | Binary Tree Maximum Path Sum | Hard | 4/5 | https://leetcode.com/problems/binary-tree-maximum-path-sum |

### BFS and Level Order
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Binary Tree Level Order Traversal | Medium | 4/5 | https://leetcode.com/problems/binary-tree-level-order-traversal |
| [ ] | Binary Tree Right Side View | Medium | 4/5 | https://leetcode.com/problems/binary-tree-right-side-view |
| [ ] | Binary Tree Zigzag Level Order Traversal | Medium | 3/5 | https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal |
| [ ] | Populating Next Right Pointers in Each Node II | Medium | 3/5 | https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii |
| [ ] | Maximum Width of Binary Tree | Medium | 3/5 | https://leetcode.com/problems/maximum-width-of-binary-tree |

### Paths, Views and LCA
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Lowest Common Ancestor of a Binary Tree | Medium | 4/5 | https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree |
| [ ] | All Nodes Distance K in Binary Tree | Medium | 4/5 | https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree |

### Construction and Serialization
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Construct Binary Tree from Preorder and Inorder Traversal | Medium | 3/5 | https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal |
| [ ] | Construct Binary Tree from Inorder and Postorder Traversal | Medium | 2/5 | https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal |
| [ ] | Maximum Binary Tree | Medium | 2/5 | https://leetcode.com/problems/maximum-binary-tree |
| [ ] | Construct Quad Tree | Medium | 4/5 | https://leetcode.com/problems/construct-quad-tree |
| [ ] | Serialize and Deserialize Binary Tree | Hard | 4/5 | https://leetcode.com/problems/serialize-and-deserialize-binary-tree |

### Basic BST Operations
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Trim a Binary Search Tree | Medium | 2/5 | https://leetcode.com/problems/trim-a-binary-search-tree |

### Inorder Property
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Minimum Distance Between BST Nodes | Easy | 2/5 | https://leetcode.com/problems/minimum-distance-between-bst-nodes |
| [ ] | Minimum Absolute Difference in BST | Easy | 2/5 | https://leetcode.com/problems/minimum-absolute-difference-in-bst |
| [ ] | Validate Binary Search Tree | Medium | 4/5 | https://leetcode.com/problems/validate-binary-search-tree |
| [ ] | Kth Smallest Element in a BST | Medium | 3/5 | https://leetcode.com/problems/kth-smallest-element-in-a-bst |
| [ ] | Binary Search Tree Iterator | Medium | 3/5 | https://leetcode.com/problems/binary-search-tree-iterator |

### Navigation and Construction
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Convert Sorted Array to Binary Search Tree | Easy | 3/5 | https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree |
| [ ] | Convert Sorted List to Binary Search Tree | Medium | 3/5 | https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree |

### Ordered Set Applications
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | My Calendar I | Medium | 3/5 | https://leetcode.com/problems/my-calendar-i |
| [ ] | My Calendar II | Medium | 3/5 | https://leetcode.com/problems/my-calendar-ii |
| [ ] | Stock Price Fluctuation | Medium | 4/5 | https://leetcode.com/problems/stock-price-fluctuation |

---

## 18. Tries
*6 questions · Learn: https://algomaster.io/learn/dsa/tries-introduction*

### Trie Implementation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Implement Trie (Prefix Tree) | Medium | 4/5 | https://leetcode.com/problems/implement-trie-prefix-tree |

### Prefix and Search
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Design Add and Search Words Data Structure | Medium | 3/5 | https://leetcode.com/problems/design-add-and-search-words-data-structure |
| [ ] | Search Suggestions System | Medium | 4/5 | https://leetcode.com/problems/search-suggestions-system |
| [ ] | Longest Word in Dictionary | Medium | 2/5 | https://leetcode.com/problems/longest-word-in-dictionary |

### Trie + Bits
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Maximum XOR of Two Numbers in an Array | Medium | 3/5 | https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array |

### Hard Trie
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Word Search II | Hard | 4/5 | https://leetcode.com/problems/word-search-ii |

---

## 19. Heaps and Priority Queues
*17 questions · Learn: https://algomaster.io/learn/dsa/heaps-introduction*

### Top K Elements
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Kth Largest Element in a Stream | Easy | 3/5 | https://leetcode.com/problems/kth-largest-element-in-a-stream |
| [ ] | Top K Frequent Elements | Medium | 5/5 | https://leetcode.com/problems/top-k-frequent-elements |
| [ ] | Top K Frequent Words | Medium | 4/5 | https://leetcode.com/problems/top-k-frequent-words |
| [ ] | K Closest Points to Origin | Medium | 4/5 | https://leetcode.com/problems/k-closest-points-to-origin |

### Two Heaps
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Find Median from Data Stream | Hard | 4/5 | https://leetcode.com/problems/find-median-from-data-stream |
| [ ] | Sliding Window Median | Hard | 4/5 | https://leetcode.com/problems/sliding-window-median |
| [ ] | IPO | Hard | 3/5 | https://leetcode.com/problems/ipo |

### K-Way Merge
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Kth Smallest Element in a Sorted Matrix | Medium | 4/5 | https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix |
| [ ] | Find K Pairs with Smallest Sums | Medium | 3/5 | https://leetcode.com/problems/find-k-pairs-with-smallest-sums |
| [ ] | Merge k Sorted Lists | Hard | 5/5 | https://leetcode.com/problems/merge-k-sorted-lists |
| [ ] | Smallest Range Covering Elements from K Lists | Hard | 3/5 | https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists |

### Greedy + Heap Scheduling
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Task Scheduler | Medium | 4/5 | https://leetcode.com/problems/task-scheduler |
| [ ] | Reorganize String | Medium | 4/5 | https://leetcode.com/problems/reorganize-string |
| [ ] | Single-Threaded CPU | Medium | 3/5 | https://leetcode.com/problems/single-threaded-cpu |
| [ ] | Process Tasks Using Servers | Medium | 3/5 | https://leetcode.com/problems/process-tasks-using-servers |
| [ ] | Furthest Building You Can Reach | Medium | 3/5 | https://leetcode.com/problems/furthest-building-you-can-reach |
| [ ] | Minimum Cost to Hire K Workers | Hard | 1/5 | https://leetcode.com/problems/minimum-cost-to-hire-k-workers |

---

## 20. Intervals
*5 questions · Learn: https://algomaster.io/learn/dsa/intervals-introduction*

### Merge and Intersect
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Merge Intervals | Medium | 5/5 | https://leetcode.com/problems/merge-intervals |
| [ ] | Insert Interval | Medium | 4/5 | https://leetcode.com/problems/insert-interval |

### Greedy Selection
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Non-overlapping Intervals | Medium | 3/5 | https://leetcode.com/problems/non-overlapping-intervals |
| [ ] | Minimum Number of Arrows to Burst Balloons | Medium | 3/5 | https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons |
| [ ] | Maximum Number of Events That Can Be Attended | Medium | 4/5 | https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended |

---

## 21. Greedy
*5 questions · Learn: https://algomaster.io/learn/dsa/greedy-introduction*

### Reachability
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Jump Game II | Medium | 4/5 | https://leetcode.com/problems/jump-game-ii |

### Running Balance and Grouping
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Gas Station | Medium | 4/5 | https://leetcode.com/problems/gas-station |
| [ ] | Split Array into Consecutive Subsequences | Medium | 1/5 | https://leetcode.com/problems/split-array-into-consecutive-subsequences |

### Hard Greedy
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Candy | Hard | 4/5 | https://leetcode.com/problems/candy |
| [ ] | Minimum Number of Refueling Stops | Hard | 4/5 | https://leetcode.com/problems/minimum-number-of-refueling-stops |

---

## 22. Data Structure Design
*8 questions*

### Key-Value Stores
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Time Based Key-Value Store | Medium | 5/5 | https://leetcode.com/problems/time-based-key-value-store |
| [ ] | Snapshot Array | Medium | 4/5 | https://leetcode.com/problems/snapshot-array |

### Randomized Design
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Insert Delete GetRandom O(1) | Medium | 5/5 | https://leetcode.com/problems/insert-delete-getrandom-o1 |

### History and Navigation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Design Browser History | Medium | 4/5 | https://leetcode.com/problems/design-browser-history |

### Cache Design
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | LRU Cache | Medium | 5/5 | https://leetcode.com/problems/lru-cache |

### Frequency Structures
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Maximum Frequency Stack | Hard | 3/5 | https://leetcode.com/problems/maximum-frequency-stack |

### Complex System Design
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Design Twitter | Medium | 3/5 | https://leetcode.com/problems/design-twitter |
| [ ] | Design a Food Rating System | Medium | 3/5 | https://leetcode.com/problems/design-a-food-rating-system |

---

## 23. Graphs I: Traversal
*15 questions · Learn: https://algomaster.io/learn/dsa/graphs-introduction*

### Grid DFS
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Number of Islands | Medium | 5/5 | https://leetcode.com/problems/number-of-islands |
| [ ] | Surrounded Regions | Medium | 3/5 | https://leetcode.com/problems/surrounded-regions |
| [ ] | Pacific Atlantic Water Flow | Medium | 4/5 | https://leetcode.com/problems/pacific-atlantic-water-flow |
| [ ] | Making A Large Island | Hard | 5/5 | https://leetcode.com/problems/making-a-large-island |

### Graph DFS
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Clone Graph | Medium | 3/5 | https://leetcode.com/problems/clone-graph |
| [ ] | All Paths From Source to Target | Medium | 4/5 | https://leetcode.com/problems/all-paths-from-source-to-target |
| [ ] | Employee Importance | Medium | 3/5 | https://leetcode.com/problems/employee-importance |
| [ ] | Time Needed to Inform All Employees | Medium | 2/5 | https://leetcode.com/problems/time-needed-to-inform-all-employees |

### BFS Shortest Path (Unweighted)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Rotting Oranges | Medium | 5/5 | https://leetcode.com/problems/rotting-oranges |
| [ ] | 01 Matrix | Medium | 3/5 | https://leetcode.com/problems/01-matrix |
| [ ] | Open the Lock | Medium | 4/5 | https://leetcode.com/problems/open-the-lock |
| [ ] | Word Ladder | Hard | 4/5 | https://leetcode.com/problems/word-ladder |
| [ ] | Bus Routes | Hard | 4/5 | https://leetcode.com/problems/bus-routes |
| [ ] | Shortest Path in a Grid with Obstacles Elimination | Hard | 3/5 | https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination |

### Cycle Detection and Bipartite
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Is Graph Bipartite? | Medium | 3/5 | https://leetcode.com/problems/is-graph-bipartite |

---

## 24. Graphs II: Paths and Connectivity
*14 questions · Learn: https://algomaster.io/learn/dsa/topological-sort-introduction*

### Topological Sort
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Course Schedule II | Medium | 4/5 | https://leetcode.com/problems/course-schedule-ii |
| [ ] | Find Eventual Safe States | Medium | 3/5 | https://leetcode.com/problems/find-eventual-safe-states |
| [ ] | Minimum Height Trees | Medium | 2/5 | https://leetcode.com/problems/minimum-height-trees |
| [ ] | Sort Items by Groups Respecting Dependencies | Hard | 2/5 | https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies |

### Union Find
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Number of Provinces | Medium | 3/5 | https://leetcode.com/problems/number-of-provinces |
| [ ] | Redundant Connection | Medium | 2/5 | https://leetcode.com/problems/redundant-connection |
| [ ] | Accounts Merge | Medium | 4/5 | https://leetcode.com/problems/accounts-merge |
| [ ] | Minimize Malware Spread | Hard | 2/5 | https://leetcode.com/problems/minimize-malware-spread |

### Shortest Path (Weighted)
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Network Delay Time | Medium | 3/5 | https://leetcode.com/problems/network-delay-time |
| [ ] | Cheapest Flights Within K Stops | Medium | 3/5 | https://leetcode.com/problems/cheapest-flights-within-k-stops |
| [ ] | Path with Maximum Probability | Medium | 2/5 | https://leetcode.com/problems/path-with-maximum-probability |
| [ ] | Path With Minimum Effort | Medium | 2/5 | https://leetcode.com/problems/path-with-minimum-effort |
| [ ] | Swim in Rising Water | Hard | 4/5 | https://leetcode.com/problems/swim-in-rising-water |

### Minimum Spanning Tree
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Min Cost to Connect All Points | Medium | 3/5 | https://leetcode.com/problems/min-cost-to-connect-all-points |

---

## 25. Graphs III: Advanced
*2 questions · Learn: https://algomaster.io/learn/dsa/euler-and-hamiltonian-paths*

### Eulerian Paths
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Reconstruct Itinerary | Hard | 4/5 | https://leetcode.com/problems/reconstruct-itinerary |
| [ ] | Cracking the Safe | Hard | 2/5 | https://leetcode.com/problems/cracking-the-safe |

---

## 26. DP Foundations and 1-D DP
*6 questions · Learn: https://algomaster.io/learn/dsa/dp-introduction*

### Linear Recurrences
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Climbing Stairs | Easy | 5/5 | https://leetcode.com/problems/climbing-stairs |
| [ ] | Min Cost Climbing Stairs | Easy | 3/5 | https://leetcode.com/problems/min-cost-climbing-stairs |
| [ ] | House Robber | Medium | 4/5 | https://leetcode.com/problems/house-robber |
| [ ] | House Robber II | Medium | 3/5 | https://leetcode.com/problems/house-robber-ii |
| [ ] | Decode Ways | Medium | 3/5 | https://leetcode.com/problems/decode-ways |

### Optimizing Transitions with a Deque
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Jump Game VI | Medium | 2/5 | https://leetcode.com/problems/jump-game-vi |

---

## 27. Knapsack
*6 questions · Learn: https://algomaster.io/learn/dsa/01-knapsack-dp-introduction*

### 0/1 Knapsack
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Partition Equal Subset Sum | Medium | 4/5 | https://leetcode.com/problems/partition-equal-subset-sum |
| [ ] | Target Sum | Medium | 3/5 | https://leetcode.com/problems/target-sum |
| [ ] | Last Stone Weight II | Medium | 3/5 | https://leetcode.com/problems/last-stone-weight-ii |

### Unbounded Knapsack
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Coin Change | Medium | 4/5 | https://leetcode.com/problems/coin-change |
| [ ] | Coin Change II | Medium | 3/5 | https://leetcode.com/problems/coin-change-ii |
| [ ] | Perfect Squares | Medium | 4/5 | https://leetcode.com/problems/perfect-squares |

---

## 28. State Machine DP
*2 questions · Learn: https://algomaster.io/learn/dsa/state-machine-dp-introduction*

| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Best Time to Buy and Sell Stock with Cooldown | Medium | 3/5 | https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown |
| [ ] | Best Time to Buy and Sell Stock III | Hard | 3/5 | https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii |

---

## 29. Longest Increasing Subsequence
*3 questions*

| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Increasing Subsequence | Medium | 4/5 | https://leetcode.com/problems/longest-increasing-subsequence |
| [ ] | Number of Longest Increasing Subsequence | Medium | 2/5 | https://leetcode.com/problems/number-of-longest-increasing-subsequence |
| [ ] | Russian Doll Envelopes | Hard | 4/5 | https://leetcode.com/problems/russian-doll-envelopes |

---

## 30. String DP
*6 questions · Learn: https://algomaster.io/learn/dsa/string-dp-introduction*

### Two-String DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Common Subsequence | Medium | 3/5 | https://leetcode.com/problems/longest-common-subsequence |
| [ ] | Edit Distance | Medium | 4/5 | https://leetcode.com/problems/edit-distance |
| [ ] | Interleaving String | Medium | 3/5 | https://leetcode.com/problems/interleaving-string |
| [ ] | Distinct Subsequences | Hard | 3/5 | https://leetcode.com/problems/distinct-subsequences |

### Segmentation
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Word Break | Medium | 4/5 | https://leetcode.com/problems/word-break |

### Pattern Matching DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Wildcard Matching | Hard | 4/5 | https://leetcode.com/problems/wildcard-matching |

---

## 31. Grid DP
*7 questions · Learn: https://algomaster.io/learn/dsa/2d-grid-dp-introduction*

| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Unique Paths II | Medium | 3/5 | https://leetcode.com/problems/unique-paths-ii |
| [ ] | Minimum Path Sum | Medium | 3/5 | https://leetcode.com/problems/minimum-path-sum |
| [ ] | Triangle | Medium | 3/5 | https://leetcode.com/problems/triangle |
| [ ] | Count Square Submatrices with All Ones | Medium | 3/5 | https://leetcode.com/problems/count-square-submatrices-with-all-ones |
| [ ] | Maximum Number of Points with Cost | Medium | 1/5 | https://leetcode.com/problems/maximum-number-of-points-with-cost |
| [ ] | Longest Increasing Path in a Matrix | Hard | 4/5 | https://leetcode.com/problems/longest-increasing-path-in-a-matrix |
| [ ] | Cherry Pickup | Hard | 3/5 | https://leetcode.com/problems/cherry-pickup |

---

## 32. Interval and Partition DP
*4 questions*

### Interval DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Longest Palindromic Subsequence | Medium | 3/5 | https://leetcode.com/problems/longest-palindromic-subsequence |
| [ ] | Burst Balloons | Hard | 4/5 | https://leetcode.com/problems/burst-balloons |

### Partition DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Palindrome Partitioning II | Hard | 3/5 | https://leetcode.com/problems/palindrome-partitioning-ii |

### DP + Binary Search
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Maximum Profit in Job Scheduling | Hard | 4/5 | https://leetcode.com/problems/maximum-profit-in-job-scheduling |

---

## 33. Advanced DP
*14 questions · Learn: https://algomaster.io/learn/dsa/tree-graph-dp-introduction*

### Tree DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | House Robber III | Medium | 3/5 | https://leetcode.com/problems/house-robber-iii |
| [ ] | Unique Binary Search Trees II | Medium | 3/5 | https://leetcode.com/problems/unique-binary-search-trees-ii |
| [ ] | Number of Ways to Arrive at Destination | Medium | 2/5 | https://leetcode.com/problems/number-of-ways-to-arrive-at-destination |
| [ ] | Binary Tree Cameras | Hard | 4/5 | https://leetcode.com/problems/binary-tree-cameras |
| [ ] | Sum of Distances in Tree | Hard | 2/5 | https://leetcode.com/problems/sum-of-distances-in-tree |

### Bitmask DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Minimum Number of Work Sessions to Finish the Tasks | Medium | 2/5 | https://leetcode.com/problems/minimum-number-of-work-sessions-to-finish-the-tasks |
| [ ] | Fair Distribution of Cookies | Medium | 1/5 | https://leetcode.com/problems/fair-distribution-of-cookies |
| [ ] | Shortest Path Visiting All Nodes | Hard | 2/5 | https://leetcode.com/problems/shortest-path-visiting-all-nodes |

### Digit DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Count Numbers with Unique Digits | Medium | 2/5 | https://leetcode.com/problems/count-numbers-with-unique-digits |
| [ ] | Number of Digit One | Hard | 3/5 | https://leetcode.com/problems/number-of-digit-one |
| [ ] | Numbers At Most N Given Digit Set | Hard | 2/5 | https://leetcode.com/problems/numbers-at-most-n-given-digit-set |

### Probability DP
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Knight Probability in Chessboard | Medium | 3/5 | https://leetcode.com/problems/knight-probability-in-chessboard |
| [ ] | Soup Servings | Medium | 2/5 | https://leetcode.com/problems/soup-servings |
| [ ] | New 21 Game | Medium | 3/5 | https://leetcode.com/problems/new-21-game |

---

## 34. Math and Geometry
*6 questions · Learn: https://algomaster.io/learn/dsa/modular-arithmetic*

### Number Basics
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Palindrome Number | Easy | 5/5 | https://leetcode.com/problems/palindrome-number |
| [ ] | Reverse Integer | Medium | 5/5 | https://leetcode.com/problems/reverse-integer |
| [ ] | Factorial Trailing Zeroes | Medium | 3/5 | https://leetcode.com/problems/factorial-trailing-zeroes |

### Geometry
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Valid Square | Medium | 2/5 | https://leetcode.com/problems/valid-square |
| [ ] | Minimum Area Rectangle II | Medium | 1/5 | https://leetcode.com/problems/minimum-area-rectangle-ii |
| [ ] | Max Points on a Line | Hard | 3/5 | https://leetcode.com/problems/max-points-on-a-line |

---

## 35. String Matching
*3 questions · Learn: https://algomaster.io/learn/dsa/introduction-to-pattern-matching*

| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Repeated String Match | Medium | 3/5 | https://leetcode.com/problems/repeated-string-match |
| [ ] | Shortest Palindrome | Hard | 4/5 | https://leetcode.com/problems/shortest-palindrome |
| [ ] | Longest Duplicate Substring | Hard | 4/5 | https://leetcode.com/problems/longest-duplicate-substring |

---

## 36. Advanced Data Structures
*2 questions · Learn: https://algomaster.io/learn/dsa/avl-tree*

### Fenwick and Segment Trees
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Range Sum Query - Mutable | Medium | 2/5 | https://leetcode.com/problems/range-sum-query-mutable |
| [ ] | Count of Smaller Numbers After Self | Hard | 4/5 | https://leetcode.com/problems/count-of-smaller-numbers-after-self |

---

## 37. Advanced Algorithms
*2 questions · Learn: https://algomaster.io/learn/dsa/line-sweep*

### Line Sweep
| Done | Question | Difficulty | Frequency | LeetCode |
|:---:|---|---|---:|---|
| [ ] | Minimum Interval to Include Each Query | Hard | 2/5 | https://leetcode.com/problems/minimum-interval-to-include-each-query |
| [ ] | The Skyline Problem | Hard | 4/5 | https://leetcode.com/problems/the-skyline-problem |
