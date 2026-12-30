class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []

        def f(board, col, posD, negD):
            r = len(board) - 1
            if r == n - 1:
                ans.append(board)
                return

            for c in range(n):
                if c in col: continue
                if r + c in negD: continue
                if r - c in posD: continue

                row = ["."] * n
                row[c] = "Q"
                row = "".join(row)
                f(board + [row], col | {c}, posD | {r - c}, negD | {r + c})

        f([], set(), set(), set())
        return ans