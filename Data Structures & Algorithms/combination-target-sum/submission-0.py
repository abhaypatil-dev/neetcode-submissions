class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if target < 0:
            return []
        if target == 0:
            return [[]]

        ans = []

        for i in range(len(nums)):
            # select
            results = self.combinationSum(nums[i:], target - nums[i])
            for result in results:
                ans.append([nums[i]] + result)

        return ans

# ([2 5 6 9], 9)

# i=0
#   results=([2 5 6 9], 7) ---> [[2 5]]
#   ans=[[2 2 5]]