# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.cache = {}
        return self.subtree(root, subRoot)

    def subtree(self, node, subroot):
        if not node and not subroot: return True
        if not node: return False
        return (
            self.isEqual(node, subroot)
            or self.subtree(node.left, subroot)
            or self.subtree(node.right, subroot)
        )
        
    def isEqual(self, p, q):
        if (p, q) in self.cache: return self.cache[(p, q)]
        if not p and not q: return True
        if p is None or q is None: return False

        left = self.isEqual(p.left, q.left)
        self.cache[(p.left, q.left)] = left
        if not left: return False

        right = self.isEqual(p.right, q.right)
        self.cache[(p.right, q.right)] = right
        if not right: return False

        self.cache[(p, q)] = p.val == q.val
        return p.val == q.val