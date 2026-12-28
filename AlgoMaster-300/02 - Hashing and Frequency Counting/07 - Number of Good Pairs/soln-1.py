class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freq: dict[int, int] = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        pairs: int = 0
        for count in freq.values():
            # Number of ways to choose 2 matching indices out of `count` occurrences
            pairs += (count * (count - 1)) // 2

        return pairs

# Frequency Combinatorial Pairs
# Time Complexity: O(n) because we count n elements in one pass and sum pairs over unique values.
# Space Complexity: O(k) because the dictionary stores up to k distinct integers from nums.