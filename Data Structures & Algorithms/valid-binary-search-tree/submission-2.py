# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.bst(root, -math.inf, math.inf)

    def bst(self, node, min_val, max_val):
        if not node: return True
        if node.val <= min_val or node.val >= max_val: return False

        L = self.bst(node.left, min_val, min(max_val, node.val))
        R = self.bst(node.right, max(min_val, node.val), max_val)
        return L and R