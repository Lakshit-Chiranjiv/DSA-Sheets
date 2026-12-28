class Solution:
    def numSplits(self, s: str) -> int:
        right_counts: dict[str, int] = {}
        left_counts: dict[str, int] = {}

        for ch in s:
            right_counts[ch] = right_counts.get(ch, 0) + 1

        exhausted_right_chars: int = 0
        good_splits: int = 0

        for ch in s:
            # Move current character from the right partition to the left partition
            left_counts[ch] = left_counts.get(ch, 0) + 1
            right_counts[ch] -= 1

            if right_counts[ch] == 0:
                exhausted_right_chars += 1

            distinct_left: int = len(left_counts)
            distinct_right: int = len(right_counts) - exhausted_right_chars

            if distinct_left == distinct_right:
                good_splits += 1

        return good_splits

# Dual-Map Split Balance with Exhaustion Counter
# Time Complexity: O(n) because we build right_counts in one pass over s of length n and evaluate each split in a second linear pass.
# Space Complexity: O(k) because both dictionaries store at most k distinct characters from s.