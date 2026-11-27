class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for i in range(9):
            arr= set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in arr:
                    return False
                else:
                    arr.add(board[i][j])

        for j in range(9):
            arr= set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in arr:
                    return False
                else:
                    arr.add(board[i][j])

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                arr = set()

                for i in range(r, r+3):
                    for j in range(c, c+3):

                        if board[i][j] == ".":
                            continue

                        if board[i][j] in arr:
                            return False

                        arr.add(board[i][j])

        return True

