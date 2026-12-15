class Solution:
    def isValidSudoku(self, board):

        # 1. Check rows
        for i in range(9):
            seen = set()

            for j in range(9):
                num = board[i][j]

                if num == ".":
                    continue

                if num in seen:
                    return False

                seen.add(num)

        # 2. Check columns
        for j in range(9):
            seen = set()

            for i in range(9):
                num = board[i][j]

                if num == ".":
                    continue

                if num in seen:
                    return False

                seen.add(num)

        # 3. Check 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seen = set()

                for i in range(3):
                    for j in range(3):
                        num = board[box_row + i][box_col + j]

                        if num == ".":
                            continue

                        if num in seen:
                            return False

                        seen.add(num)

        return True