class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        total_subarrays = 0
        streak = 0  # Number of valid zero subarrays ending at current index

        for num in nums:
            if num == 0:
                streak += 1
                total_subarrays += streak
            else:
                streak = 0

        return total_subarrays

# Per-Index Zero Streak Accumulation
# Time Complexity: O(n) in the worst case because we visit each of the n elements once in a single pass.
# Space Complexity: O(1) auxiliary space because only two integer variables are used regardless of input size.