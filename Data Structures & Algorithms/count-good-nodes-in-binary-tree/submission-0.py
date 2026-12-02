# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.good(root, -101)

    def good(self, node, best):
        if not node: return 0
        L = self.good(node.left, max(best, node.val))
        R = self.good(node.right, max(best, node.val))
        return L + R + int(node.val >= best)