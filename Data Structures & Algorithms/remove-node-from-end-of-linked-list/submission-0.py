# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        [1,2,3,4], n = 2
             |

           s
                f
        s should park at the node before target, 
        f walk n extra step, then s and f walk together stop when not f.next
        s.next is removed node

        s.next = s.next.next

        edge case: n = 1: removed the last node - same
        edge case: n = 4 (len of list): f = None; head = head.next

        TC: O(N)
        SC: O(N)
        """
        s, f = head, head
        for _ in range(n):
            f = f.next

        if f == None:
            head = head.next
            return head

        while f and f.next:
            s = s.next
            f = f.next

        s.next = s.next.next

        return head














