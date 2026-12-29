# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        """

                2
        1               3

        root = [4,3,5,2,null,2.5, 2.1, null, null], k = 2

        stack: 4, 3, 
        k -= 1
        append its right
        while k > 0:
            pop stack and append right
        k -= 1
        pop 

        return poped node.val



        """
        stack = [] # 4, 3, 
        node = root # k = 1

        while node or stack:
            while node:
                stack.append(node) 
                node = node.left

            node = stack.pop()
            k -= 1
            # stack.append(node.right) - bug

            if k == 0:
                return node.val

            # stack.append(node.right) - bug - 不能append因为我们要 check right left
            # *left是在前面while loop， 不能 pop出来，所以 不能加入stack
            # -> 只能update node
            # *right 是在stack 里面check 所以需要 append 前面 node
            # -> 需要 update node 才能检查right 的left
            node = node.right
                











