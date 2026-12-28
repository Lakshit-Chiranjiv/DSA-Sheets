class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        counts: dict[str, int] = {}

        for ch in text:
            counts[ch] = counts.get(ch, 0) + 1

        # 'l' and 'o' appear twice per "balloon", so each pair forms one instance
        return min(
            counts.get("b", 0),
            counts.get("a", 0),
            counts.get("l", 0) // 2,
            counts.get("o", 0) // 2,
            counts.get("n", 0),
        )

# Character Frequency Bottleneck
# Time Complexity: O(n) because we scan the string of length n once and take the minimum of five values.
# Space Complexity: O(k) because the dictionary stores up to k unique characters found in text.