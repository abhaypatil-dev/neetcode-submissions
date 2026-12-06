class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        ans = [[]]
        nums.sort()
        seen = set()

        for i in range(len(nums)):
            if nums[i] in seen:
                continue
            seen.add(nums[i])
            results = self.subsetsWithDup(nums[i + 1:])
            for result in results:
                ans.append([nums[i]] + result)

        return ans