# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        """
        [4,3,5,2,null]
         |

         add node and its left children to stack
        

        k = 4
        pop(0) - 2
        check its right, if needed, add right to stack

        pop k times
    4-1 = 3 - 1 = 2 - 1 = 1-1 = 0

    python:
    有没有efficent pop(0) 的方法

collections.deque（首选）	d.popleft()	O(1)

        """
        # k = 3
        stack = [] # 3
        node = root # 
        while node or stack:
            while node: # 2, 1， 3
                stack.append(node)
                node = node.left

            # if stack and k > 0:
            # result = stack.pop() # 2  - not result yet
            node = stack.pop()
            # 每pop一个 就检查right child
            k -= 1 # 1
            if k == 0:
                return node.val
                # if result.right:
            # stack.append(result.right)
            node = node.right # 3 #检查右边， 大小是 left < node < right
        








