# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        base case:
        none - return itself

        one node:
            if children: swap left and right
        return node itself
        """
        if not root:
            return root
        
        # if root: # 已经上面check了 root 是valid的

        # root.left = self.invertTree(root.right) - bug: 如果写两行 那么下一行的left 就不是original left
        # root.right = self.invertTree(root.left)
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)

        # return self.invertTree(root) bug: 已经invert了
        return root


























