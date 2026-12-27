class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # Sort in-place so the majority element spans past the midpoint
        nums.sort()
        return nums[len(nums) // 2]

# Sorted Midpoint Selection
# Time Complexity: O(n log n) because sorting the list of n elements dominates the runtime.
# Space Complexity: O(n) in Python because Timsort can use up to linear auxiliary space in the worst case.