# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        head = [1,2,3,4], index = 1
        use slow and fast (speed *2) to detect cycle, if meet: cycle  
        """

        s, f = head, head

        while f and f.next:
            s = s.next
            f = f.next.next
            
            if s == f:
                return True
        return False
