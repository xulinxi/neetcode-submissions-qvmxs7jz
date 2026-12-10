# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        """
        if p and q both None: T
        if p or q None (one of them None): False (这个Or 在 AND 后面 就不会有both None的 case)
        (如果都 valid ，就可以对比val)
        return False if p.val ! q.val and not isSameTree(p.right, q.right) and isSameTree(p.left, q.left)
        对比 node 然后 children的values

        """
        # if not p and not q:
        #     return True
        # # elif p or q: # bug: p and q are not the same! this will fail if they both
        # #     return False
        # elif not p or not q:
        #     return False

        if not (p and q):
            return p == q

        # return True if p.val == q.val and self.isSameTree(p.right, q.right) and self.isSameTree(p.left, q.left) else False
        return p.val == q.val and self.isSameTree(p.right, q.right) and self.isSameTree(p.left, q.left)
        #     return True
        # else:
        #     return False
        