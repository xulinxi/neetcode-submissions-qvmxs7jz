# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """

        if root:
            if p == root or q == root: return root
            elif p < root and q < root: search left: return lowestCommonAncestor(root.left, q, p)
            elif p > root and q > root: search left: return lowestCommonAncestor(root.right, q, p)
            else: # one </> the other one opposite
                return root

        """
        if root:
            if p == root or q == root: return root
            elif p.val < root.val and q.val < root.val: # search left: 
                return self.lowestCommonAncestor(root.left, p, q)
            elif p.val > root.val and q.val > root.val: # search left: 
                return self.lowestCommonAncestor(root.right, p, q)
            else: # one </> the other one opposite
                return root




        