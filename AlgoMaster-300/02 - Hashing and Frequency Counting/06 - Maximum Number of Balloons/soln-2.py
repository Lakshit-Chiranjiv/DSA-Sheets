class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        balloon_counts: dict[str, int] = {
            "b": 0,
            "a": 0,
            "l": 0,
            "o": 0,
            "n": 0,
        }

        for ch in text:
            if ch in balloon_counts:
                balloon_counts[ch] += 1

        # Each "balloon" needs two 'l's and two 'o's
        balloon_counts["l"] //= 2
        balloon_counts["o"] //= 2

        return min(balloon_counts.values())

# Filtered Target-Letter Counts
# Time Complexity: O(n) because we scan text of length n once and take the minimum of five values.
# Space Complexity: O(1) because the dictionary always holds exactly five target letters.