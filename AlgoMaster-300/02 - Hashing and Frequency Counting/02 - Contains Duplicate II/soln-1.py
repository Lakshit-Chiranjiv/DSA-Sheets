class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        last_seen: dict[int, int] = {}

        for idx, num in enumerate(nums):
            # Only the most recent index can be within distance k of idx
            if num in last_seen and idx - last_seen[num] <= k:
                return True
            last_seen[num] = idx

        return False

# Last-Seen Index Map
# Time Complexity: O(n) because we scan the array once and do constant-time dictionary lookups.
# Space Complexity: O(n) in the worst case because the dictionary can store every element in the array.