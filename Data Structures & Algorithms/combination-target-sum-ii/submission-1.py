class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        if target == 0:
            return [[]]
        if target < 0:
            return []

        ans = []
        seen = set()
        candidates.sort()

        for i in range(len(candidates)):
            if candidates[i] in seen:
                continue
            seen.add(candidates[i])

            # select
            results = self.combinationSum2(candidates[i + 1:], target - candidates[i])
            for result in results:
                ans.append([candidates[i]] + result)

        return ans