class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %= n
        if k == 0:
            return

        rotated = []
        # Append the last k elements first, then the first n - k elements
        for num in nums[n - k :]:
            rotated.append(num)
        for num in nums[: n - k]:
            rotated.append(num)

        # Copy back into nums in-place
        for idx in range(n):
            nums[idx] = rotated[idx]

# Extra-Array Two-Segment Copy Rotation
# Time Complexity: O(n) because we slice, append, and copy back each of the n elements once.
# Space Complexity: O(n) because the auxiliary rotated list stores all n elements.