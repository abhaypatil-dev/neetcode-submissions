class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s, f = 0, 0
        while s == 0 or s != f:
            s = nums[s]
            f = nums[nums[f]]

        f = 0
        while s != f:
            s = nums[s]
            f = nums[f]

        return s

# Treating this as a Linked List
# There exists only one node which has multiple other nodes pointing to it

# nums: 1 2 3 4 4
# indx: 0 1 2 3 4

# 1 ---> 2 ---> 3 ---> 4 ---> 