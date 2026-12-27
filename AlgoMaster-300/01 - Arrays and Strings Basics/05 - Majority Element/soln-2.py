class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        balance = 0

        for num in nums:
            if balance == 0:
                # Start a new candidate when prior pairs have cancelled out
                candidate = num
                balance = 1
            elif num == candidate:
                balance += 1
            else:
                # Cancel one vote against a different element
                balance -= 1

        return candidate

# Pairwise Majority Cancellation Scan
# Time Complexity: O(n) because we scan each of the n elements once without sorting.
# Space Complexity: O(1) auxiliary space because only one candidate and one counter variable are used.