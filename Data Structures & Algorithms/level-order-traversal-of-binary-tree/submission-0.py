# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        queue

        python notes:
        queue
        list pop 
        priority queue syntax (not related but need refresh)

        BFS; queue
        for each node:  push in its children
        record down level count == curr queue length b/c previous level is popped 
        python naming convention

        TC: O(N) - node count
        SC: O(H) - queue size 
        """
        if not root:
            return []
        queue = [root] # FIFO
        result = []

        while queue:
            levelSize = len(queue)
            currLevelValues = []
            for _ in range(levelSize):
                currNode = queue.pop(0)
                # if node:
                currLevelValues.append(currNode.val)
                if currNode.left:
                    queue.append(currNode.left)
                if currNode.right:
                    queue.append(currNode.right)
            result.append(currLevelValues)

        return result