class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # Start with the shortest word as the initial prefix candidate
        prefix = strs[0]
        for word in strs[1:]:
            if len(word) < len(prefix):
                prefix = word

        for word in strs:
            # Stop early if either string is empty
            if not word or not prefix:
                return ""

            # Trim from the right until prefix matches the start of word
            trim_len = len(prefix)
            while trim_len > 0 and word[:trim_len] != prefix:
                trim_len -= 1
                prefix = prefix[:trim_len]

        return prefix
        
# Shortest-Word Horizontal Prefix Trimming
# Time Complexity: O(n * m) in the worst case because we scan up to n strings and trim up to m characters.
# Space Complexity: O(m) in the worst case due to storing and slicing the prefix string of length up to m.