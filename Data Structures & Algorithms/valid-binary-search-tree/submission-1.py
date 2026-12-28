# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        """
        base case:
        
        check when root valid
        rule out invalid ones
        invalid cases
        
        left > root, right, right < root, left


        """
        # if not root:
        #     return True

        def checkValid(node, lower, upper):
            # bug need to check base case
            if not node:
                return True
            
            # if lower > node.val or upper < node.val:
            #     return False
            if not lower < node.val < upper:
                return False

            # if node.left and node.right:
            #     left = checkValid(node.left, node.left.val, node.val)
            #     right = checkValid(node.right, node.val, node.right.val)

            #     return left and right
            
            # else:
            return checkValid(node.left, lower, node.val) and checkValid(node.right, node.val, upper)


        # return checkValid(root, root.val, root.val) bug - need to update to -inf and inf b/c checkValid doesn't pass in node.left's and node.right's vals
        # return checkValid(root, float("inf"), float("-inf")) - bug: 这里不是对比大小！ 这里只是一个placer
        return checkValid(root, float("-inf"), float("inf"))
















