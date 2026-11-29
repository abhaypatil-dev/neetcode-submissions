# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        self.depth = {}

        def f(node):
            if not node:
                return 0

            d = self.diameter(node)
            print(f"Node: {node.val}, Diameter: {d}")

            self.ans = max(self.ans, d)
            f(node.left)
            f(node.right)

        f(root)
        return self.ans

    def diameter(self, node):
        L = self.maxDepth(node.left)
        R = self.maxDepth(node.right)
        print(node.val, L, R)
        return L + R

    def maxDepth(self, node):
        if not node:
            return 0

        if node in self.depth:
            return self.depth[node]

        ans = 1 + max(self.maxDepth(node.left), self.maxDepth(node.right))
        self.depth[node] = ans
        return ans