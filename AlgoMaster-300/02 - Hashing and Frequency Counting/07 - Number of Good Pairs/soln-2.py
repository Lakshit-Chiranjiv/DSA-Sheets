class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        seen: dict[int, int] = {}
        good_pairs: int = 0

        for num in nums:
            # Each prior occurrence of `num` pairs with this current index
            prior_count: int = seen.get(num, 0)
            good_pairs += prior_count
            seen[num] = prior_count + 1

        return good_pairs

# Single-Pass Running Pair Count
# Time Complexity: O(n) because we visit each of the n elements once with O(1) dictionary lookups.
# Space Complexity: O(k) because the dictionary stores up to k distinct integers seen so far.