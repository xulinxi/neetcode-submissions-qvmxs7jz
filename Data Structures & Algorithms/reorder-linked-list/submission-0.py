# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        [2,4,6,8]
         2-4

         reverse second one: 8-6
         merge: 2-8-4-6

[2,4,6,8,10]
     s
           f
2-4-6
8-10 -> 10-8
2-10-4-8-6
s.next is second

        """
        # if not head:
        #     return None
        def reverseList(li): # return reverse List
            prev = None
            curr = li # 6-8
                #       prev
                #           curr

            while curr: # 6
                next_ = curr.next # 8

                curr.next = prev # None <- 6
                prev = curr #
                curr = next_

            return prev # 8-6

        # find mid to split second list  [2,4,6,8]
        s, f = head, head.next # s = 2; f = 4
        while f and f.next: #8, none
            s = s.next # s = 4
            f = f.next.next # f = 8
        second = s.next # second = 6-8
        s.next = None

        # l2 is reversed second
        l2 = reverseList(second)  # 8-6
        l1 = head  # 2-4
        prehead = ListNode(None)  #
        cur = prehead #
        while l1 and l2:  # 2-4 and 8-6
            cur.next = l1 # prehead - 2
            l1 = l1.next # 4
            cur = cur.next # cur at 2
            cur.next = l2 #prehead-2-8
            l2 = l2.next # 6
            cur = cur.next # 8

        cur.next = l1 if l1 else l2

        # return prehead.next # bug: don't need to return anything once modify




