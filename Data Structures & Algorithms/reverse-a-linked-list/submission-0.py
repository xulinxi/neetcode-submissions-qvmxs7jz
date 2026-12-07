# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        [0,1,2,3]
         |

         None <- 1
          prev.  curr.  next

        """
        prev = None
        curr = head
        
        while curr:
            next_ = curr.next
            curr.next = prev
            # next_.next = curr - bug; 只需要update curr and prev's link
            
            prev = curr
            curr = next_

        return prev
