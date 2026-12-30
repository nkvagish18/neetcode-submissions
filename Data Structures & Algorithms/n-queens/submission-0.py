class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        board = [["."] * n for _ in range(n)]

        def isSafe(row, col):
            # Check upper column
            for i in range(row):
                if board[i][col] == "Q":
                    return False

            # Check upper-left diagonal
            i, j = row - 1, col - 1
            while i >= 0 and j >= 0:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j -= 1

            # Check upper-right diagonal
            i, j = row - 1, col + 1
            while i >= 0 and j < n:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j += 1

            return True

        def solve(row):
            if row == n:
                ans.append(["".join(r) for r in board])
                return

            for col in range(n):
                if isSafe(row, col):
                    board[row][col] = "Q"

                    solve(row + 1)

                    board[row][col] = "."

        solve(0)
        return ans