class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k <= 0:
            return False

        window: set[int] = set()

        for i, num in enumerate(nums):
            if num in window:
                return True

            window.add(num)

            # Evict the element that is now more than k steps behind
            if i >= k:
                window.remove(nums[i - k])

        return False

# Fixed-Distance Sliding Window Set
# Time Complexity: O(n) because each element is checked, added, and removed at most once.
# Space Complexity: O(min(n, k)) because the set only holds elements within distance k.