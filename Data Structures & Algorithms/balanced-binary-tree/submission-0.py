# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced, _ = self.getHeight(root)
        return balanced
        # left subtree is balanced
        # right subtree is balanced
        # node itself is balanced

    def getHeight(self, node):
        if not node:
            return True, 0

        balanced_L, height_L = self.getHeight(node.left)
        balanced_R, height_R = self.getHeight(node.right)
        return balanced_L and balanced_R and abs(height_L - height_R) <= 1, max(height_L, height_R) + 1
        