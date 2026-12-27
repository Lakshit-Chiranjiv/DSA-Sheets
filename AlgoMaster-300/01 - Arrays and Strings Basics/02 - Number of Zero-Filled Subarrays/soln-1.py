class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        total_subarrays = 0
        zero_run = 0  # Consecutive zero count in the current block

        for num in nums:
            if num == 0:
                zero_run += 1
            elif zero_run > 0:
                # Add all subarrays formed by this zero block and reset
                total_subarrays += (zero_run * (zero_run + 1)) // 2
                zero_run = 0

        # Flush the last block in case the array ends with zeros
        total_subarrays += (zero_run * (zero_run + 1)) // 2
        return total_subarrays

# Contiguous Zero-Run Subarray Formula
# Time Complexity: O(n) in the worst case because we make a single pass through all n elements.
# Space Complexity: O(1) auxiliary space because only a few integer counters are maintained.