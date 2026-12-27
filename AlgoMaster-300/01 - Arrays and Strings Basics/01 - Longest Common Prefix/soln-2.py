class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        # Sort lexicographically so the most different strings are at the ends
        strs.sort()
        first = strs[0]
        last = strs[-1]

        prefix_len = 0
        # Compare character-by-character up to the shorter of the two boundary words
        while prefix_len < len(first) and prefix_len < len(last):
            if first[prefix_len] != last[prefix_len]:
                break
            prefix_len += 1

        return first[:prefix_len]

# Lexicographical Sort and Boundary Prefix Scan
# Time Complexity: O(n * m * log n) in the worst case because sorting n strings of length up to m dominates comparisons.
# Space Complexity: O(1) auxiliary space beyond the input list (excluding sorting internals).