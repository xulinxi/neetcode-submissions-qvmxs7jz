# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        if one of p or q == root: return root

        they are in two different branches:
        one > root and one < root: return root

        if both > or < search one of branches

        TC: O(logN)
        SC: O(H)
        """
        if p == root or q == root:
            return root

        if p.val < root.val < q.val or q.val < root.val < p.val:
            return root

        if p.val < root.val and q.val < root.val: # search left
            return self.lowestCommonAncestor(root.left, p, q)
        
        if p.val > root.val and q.val > root.val: # search right
            return self.lowestCommonAncestor(root.right, p, q)












