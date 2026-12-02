# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans = -math.inf
        self.tree(root)
        return self.ans
        
    def tree(self, node):
        if not node: return -math.inf

        L = self.tree(node.left)
        R = self.tree(node.right)
        self.ans = max(self.ans, node.val + max(0, L) + max(0, R))
        return node.val + max(L, R, 0)