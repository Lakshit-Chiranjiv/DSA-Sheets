class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Check each row independently
        for row in range(9):
            seen: dict[str, int] = {}
            for col in range(9):
                val = board[row][col]
                if val == ".":
                    continue
                if val in seen:
                    return False
                seen[val] = 1

        # Check each column independently
        for col in range(9):
            seen = {}
            for row in range(9):
                val = board[row][col]
                if val == ".":
                    continue
                if val in seen:
                    return False
                seen[val] = 1

        # Check each 3x3 sub-box independently
        for box in range(9):
            seen = {}
            start_row = (box // 3) * 3
            start_col = (box % 3) * 3
            for r_offset in range(3):
                for c_offset in range(3):
                    val = board[start_row + r_offset][start_col + c_offset]
                    if val == ".":
                        continue
                    if val in seen:
                        return False
                    seen[val] = 1

        return True

# Three-Pass Unit Hash Maps
# Time Complexity: O(1) because the board size is fixed at 9x9 (81 cells) across three passes.
# Space Complexity: O(1) because each unit map holds at most 9 digit entries.