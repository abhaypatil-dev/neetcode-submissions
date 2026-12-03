class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
        ans = [[]]

        for i in range(len(nums)):
            results = self.subsets(nums[i + 1:])
            for result in results:
                ans.append([nums[i]] + result)

        return ans

# [1 2 3]
# i=0
#   nums[i]=1, results=[[], [2], [3], [2 3]]
#   ans=[], ans=[[1], [1 2], [1 3], [1 2 3]]

#   subsets([2 3])
#       nums

# i=1
#   nums[i]=2, results=[[], [3]]
#   ans=[[1], [1 2], [1 3], [1 2 3], [2], [2 3]]

# i=2
#   nums[i]=3, results=[[]]
#   ans=[[1], [1 2], [1 3], [1 2 3], [2], [2 3], [3]]