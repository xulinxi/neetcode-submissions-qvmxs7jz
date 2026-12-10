# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        """
        [1,2,4],[1,3,5],[3,6],[],[]
         
        for loop (0, len(lists), 2):
        merge every i and i+1 if i+1 < len(lists)
        merge until len(res) == 1
        res
        """

        # if len(lists) == 1: bug: what about None input? len == 1 can be taken care of using the main function
            # return lists[0]
        if len(lists) == 0:
            return None

        def mergeLists(l1, l2):
            curr = prehead = ListNode(None)

# bug: need to sort the lists
            while l1 and l2:
                # curr.next = l1
                # l1 = l1.next
                # curr = curr.next

                # curr.next = l2
                # l2 = l2.next
                # curr = curr.next

                if l1.val <= l2.val:
                    curr.next = l1
                    l1 = l1.next
                else:
                    curr.next = l2
                    l2 = l2.next
                curr = curr.next

            curr.next = l1 if l1 else l2
            return prehead.next

        while len(lists) > 1:
            for i in range(0, len(lists), 2):
                list1 = lists.pop(0)
                list2 = lists.pop(0)
                lists.append(mergeLists(list1, list2))
        print(lists)
        return lists[0]
        