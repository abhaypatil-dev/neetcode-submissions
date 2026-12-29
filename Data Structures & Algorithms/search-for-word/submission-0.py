class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        R, C = len(board), len(board[0])
        
        def f(r, c, seen, i):
            if i == len(word): return True
            if not (0 <= r < R): return False
            if not (0 <= c < C): return False
            if (r, c) in seen: return False
            if board[r][c] != word[i]: return False

            # explore all directions
            return (
                f(r + 1, c, seen | {(r, c)}, i + 1) or  
                f(r - 1, c, seen | {(r, c)}, i + 1) or
                f(r, c + 1, seen | {(r, c)}, i + 1) or
                f(r, c - 1, seen | {(r, c)}, i + 1)
            )

        for r in range(R):
            for c in range(C):
                if f(r, c, set(), 0):
                    return True
        return False