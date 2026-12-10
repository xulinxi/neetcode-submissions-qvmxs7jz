# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        [0, 1, 2, 3, 4, 5, 6]
                 s
                        f
        
        find mid point:
            - s: walks 1 step; f walks 2 steps until not f.next.next
            - s.next is second list



        revert second list: second list = s.next
            helper

        
        merge
        while prehead and curr
         curr.next = l1; l1 = l1.next
         curr = curr.next; curr.next = l2...

        curr.next = l1 if l1 else l2



        TC: O(N)
        SC: O(1) - pointers

        [0, 1, 2, 3, 4, 5, 6]
                   s
                           f
        """
        if not head.next:
            return

        # find mid
        s, f = head, head
        while f.next and f.next.next:
            s = s.next 
            f = f.next.next
        

        second = s.next # 4-5-6
                        # prev
                         #   cur
        # reverse second 
        # cut the link
        s.next = None


        def reverseList(li):
            prev = None
            cur = li # 4

            while cur:
                next_ = cur.next
                cur.next = prev
                prev = cur
                cur = next_
            return prev

        l1 = head
        l2 = reverseList(second)
        curr = prehead = ListNode(None)
        # merge
        while l1 and l2: # 0123; 654
            curr.next = l1
            l1 = l1.next
            curr = curr.next

            curr.next = l2
            l2 = l2.next
            curr = curr.next

        curr.next = l1 if l1 else l2

        # return prehead



        
        





































