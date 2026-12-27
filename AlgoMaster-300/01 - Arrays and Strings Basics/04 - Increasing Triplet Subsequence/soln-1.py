class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float("inf")
        second = float("inf")

        for num in nums:
            if num <= first:
                # Update candidate for smallest element so far
                first = num
            elif num <= second:
                # Update candidate for second element after a valid smaller number
                second = num
            else:
                # Found a third element strictly greater than both first and second
                return True

        return False

# Two-Threshold Greedy Scan
# Time Complexity: O(n) because we examine each of the n elements once in a single pass.
# Space Complexity: O(1) auxiliary space because only two threshold variables are stored.