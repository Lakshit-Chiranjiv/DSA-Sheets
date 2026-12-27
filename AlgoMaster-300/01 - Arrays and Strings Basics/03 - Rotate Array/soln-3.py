class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %= n
        if k == 0:
            return

        placed_count = 0
        start = 0

        while placed_count < n:
            current_idx = start
            held_value = nums[start]

            # Chase one full cycle back to start
            while True:
                next_idx = (current_idx + k) % n
                nums[next_idx], held_value = held_value, nums[next_idx]
                current_idx = next_idx
                placed_count += 1
                if current_idx == start:
                    break

            start += 1

# Cyclic Element Replacement Rotation
# Time Complexity: O(n) because each of the n elements is placed into its final position once.
# Space Complexity: O(1) auxiliary space because only a few index and value variables are used.