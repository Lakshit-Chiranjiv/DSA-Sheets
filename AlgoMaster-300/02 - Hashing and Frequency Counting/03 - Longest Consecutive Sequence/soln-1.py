class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        present: dict[int, bool] = {}
        for num in nums:
            present[num] = True

        longest: int = 0

        for num in present:
            # Only start a forward walk from the start of a consecutive run
            if (num - 1) not in present:
                next_num: int = num + 1
                length: int = 1

                while next_num in present:
                    length += 1
                    next_num += 1

                if length > longest:
                    longest = length

        return longest

# Sequence-Start Forward Walk
# Time Complexity: O(n) because each element is inserted once and each consecutive sequence is walked once from its start.
# Space Complexity: O(n) because the dictionary stores each unique number in the input.