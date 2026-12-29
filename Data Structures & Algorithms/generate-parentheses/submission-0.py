class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []

        def f(openN, closeN, stack):
            if openN == closeN == n:
                ans.append("".join(stack))
                return
            
            if openN < n:
                f(openN + 1, closeN, stack + ["("])

            if closeN < openN:
                f(openN, closeN + 1, stack + [")"])

        f(0, 0, [])
        return ans

# stack = (((
