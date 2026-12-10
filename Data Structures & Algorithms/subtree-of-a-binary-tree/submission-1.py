# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        """
        if not root and subRoot:
            return False

        check if same tree or subroot
        def isSameTree(p, q):
            if not (p and q):
                return p.val == q.val
            return isSameTree(q.right, p.right) and isSameTree(q.left, p.left)


        return isSame(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        """
        if not (root and subRoot):
            return False

        # check if same tree or subroot
        def isSameTree(p, q):
            if not (p and q):
                return p == q
            return p.val == q.val and isSameTree(q.right, p.right) and isSameTree(q.left, p.left)


        return isSameTree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)





        