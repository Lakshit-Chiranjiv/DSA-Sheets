class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows: dict[int, dict[str, bool]] = {}
        cols: dict[int, dict[str, bool]] = {}
        boxes: dict[tuple[int, int], dict[str, bool]] = {}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue

                box_key = (r // 3, c // 3)

                if r not in rows:
                    rows[r] = {}
                if c not in cols:
                    cols[c] = {}
                if box_key not in boxes:
                    boxes[box_key] = {}

                if val in rows[r] or val in cols[c] or val in boxes[box_key]:
                    return False

                # Record the digit across its row, column, and 3x3 box
                rows[r][val] = True
                cols[c][val] = True
                boxes[box_key][val] = True

        return True

# Single-Pass Grouped Hash Maps
# Time Complexity: O(1) because we inspect each of the 81 cells on the fixed 9x9 board once.
# Space Complexity: O(1) because the row, column, and box dictionaries hold at most 81 entries total.