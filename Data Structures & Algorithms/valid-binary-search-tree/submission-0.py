# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        """
        check:
        - current: if node.left and node.right: node.left.val < node.val < right (can separate them into different checks)
        - then check if left and right are valid
        """
        def isValid(node, low, high):
            if not node:
                return True
                
            # if not node.right and not node.left: - bug 就算是Leaf 也要检查low & high
            #     return True

            # if node.right:
            #     high = node.right.val
            # if node.left:
            #     low = node.left.val

            if not low < node.val < high:
                return False

            return isValid(node.left, low, node.val) and isValid(node.right, node.val, high)
            

        # return isValid(root, root.val, root.val)
        return isValid(root, float('-inf'), float('inf')) 
