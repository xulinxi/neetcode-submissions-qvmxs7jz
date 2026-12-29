# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        """
        root = [-15,10,20,null,null,15,5,-5]

        nonlocal max_path_sum = 
        helper:

        return curr max branch to upper
        update global max path sum via itself as root

        base case:
        none: return 0, doesn't update max_path_sum
        node: <= 0 , return 0, still update max_path_sum if all neg
        node: > 0, return max(branch to upper) and update gobal


            

#  -15
# -16 -14

# -15


python syntax:
nonlocal


        """
        
        max_path_sum = root.val
         
        def updateMaxPath(node):
            nonlocal max_path_sum

            if not node:
                return 0
            # if node.val <= 0:

            #     return 0
            left, right = max(0, updateMaxPath(node.left)), max(0, updateMaxPath(node.right))
            curr_path = left + right + node.val
            max_path_sum = max(curr_path, max_path_sum)
            return max(left, right) + node.val


        updateMaxPath(root)
        return max_path_sum









