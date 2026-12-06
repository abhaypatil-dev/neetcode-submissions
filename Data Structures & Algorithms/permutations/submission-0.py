class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
            
        ans = []

        for i in range(len(nums)):
            perms = self.permute(nums[:i] + nums[i + 1:])
            for perm in perms:
                ans.append([nums[i]] + perm)

        return ans