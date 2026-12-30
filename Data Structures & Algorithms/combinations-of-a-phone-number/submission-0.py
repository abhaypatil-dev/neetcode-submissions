class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        mp = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        ans = []

        def f(i, s):
            if i == len(digits):
                ans.append("".join(s))
                return

            for ch in mp[digits[i]]:
                f(i + 1, s + [ch])

        f(0, [])
        return ans