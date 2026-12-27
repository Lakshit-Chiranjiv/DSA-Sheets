class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %= n
        if k == 0:
            return

        def reverse_range(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        # Reverse full array, then reverse the first k and remaining n - k parts
        reverse_range(0, n - 1)
        reverse_range(0, k - 1)
        reverse_range(k, n - 1)

# Three-Step In-Place Array Reversal
# Time Complexity: O(n) because every element is swapped at most a constant number of times across three reversals.
# Space Complexity: O(1) auxiliary space because swaps happen in-place with only a few index variables.