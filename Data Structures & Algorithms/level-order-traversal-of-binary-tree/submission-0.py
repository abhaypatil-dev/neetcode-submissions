# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        q = deque()
        q.append(root)

        while q:
            curr = []
            while q:
                curr.append(q.popleft())
            ans.append(curr)
            for node in curr:
                if not node: continue
                q.append(node.left)
                q.append(node.right)
        
        res = []
        for lst in ans:
            res.append([node.val for node in lst if node])
        return res[:-1]


# q = [2 3]
# curr = [2 3]
# ans = [[1][2 3]]