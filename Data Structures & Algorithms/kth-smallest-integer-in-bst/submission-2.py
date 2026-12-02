# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.f = {}
        self.bst(root)
        # for ke, v in self.f.items():
        #     print(ke.val, v)

        node = root
        i = self.f[node][0] + 1
        while i != k:
            if i > k:
                node = node.left
                i -= 1 + self.f[node][1]
            else:
                node = node.right
                i += 1 + self.f[node][0]

        return node.val

    def bst(self, node):
        if not node: return 0
    
        L = self.bst(node.left)
        R = self.bst(node.right)
        self.f[node] = (L, R)

        return L + R + 1

# Each node must know how many nodes on the left and right: O(n)
# Walk the BST: O(logn)