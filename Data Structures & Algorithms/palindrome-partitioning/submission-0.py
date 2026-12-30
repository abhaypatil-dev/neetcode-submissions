class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []

        def f(curr, i):
            if i == len(s):
                ans.append(curr)
                return

            for j in range(i, len(s)):
                if self.isPalindrome(s[i:j + 1]):
                    f(curr + [s[i:j + 1]], j + 1)

        f([], 0)
        return ans


    def isPalindrome(self, s):
        L, R = 0, len(s) - 1
        while L <= R:
            if s[L] != s[R]:
                return False
            L += 1
            R -= 1
        return True

# aabab
# [(a,a,b,a,b) (a,aba,b) (aa,b,a,b) (aa,bab)]

# curr=[a], 1