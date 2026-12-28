class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        cycle = 2 * (numRows - 1)
        chars = []

        for row in range(numRows):
            step = cycle - 2 * row
            for idx in range(row, len(s), cycle):
                # Downward-stroke character on every row
                chars.append(s[idx])
                # Diagonal-stroke character only on interior rows
                diag_idx = idx + step
                if 0 < row < numRows - 1 and diag_idx < len(s):
                    chars.append(s[diag_idx])

        return "".join(chars)

# Row-Wise Cycle Jumping
# Time Complexity: O(n) because each of the n characters in s is visited once.
# Space Complexity: O(n) because chars stores the n output characters before joining.