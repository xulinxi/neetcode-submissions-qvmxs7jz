# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        """
        base case:
        both none: true
        one none, one node: false

        both one node no children: compare value

        both node with children: compare children and their nodes val

        1,2,3,  1,2,3
        """
        if not (p and q): # if at least one of none
            return p == q # pass when both none

        # if (not p and q) or (not q and p):
        #     return False
        
        # both valid
        return  p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)