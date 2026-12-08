# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        list1 = [1,2,4], 
                l1
        
        list2 = [1,3,5]
                 l2
        prehead = curr
        l1.val < l2.val:
        curr.next = l1
        l1 = l1.next
        ....
        """
        # prehead = curr # bug: curr is pointer, prehead need to be a note, start with curr pointing to prehead, so prehead.next is the merged list
        prehead = ListNode(None)
        curr = prehead
        
        l1, l2 = list1, list2
        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next

            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next

        curr.next = l1 if l1 else l2



        return prehead.next













