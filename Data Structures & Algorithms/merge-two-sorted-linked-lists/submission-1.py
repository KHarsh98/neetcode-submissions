# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        newHead, prev = None, ListNode()
        
        while list1 and list2:
            if list1.val <= list2.val:
                curr = ListNode(list1.val)
                list1 = list1.next

            else:
                curr = ListNode(list2.val)
                list2 = list2.next

            prev.next = curr
            prev = prev.next

            if not newHead:
                newHead = prev

        while list1:
            curr = ListNode(list1.val)
            prev.next = curr
            prev = prev.next
            list1 = list1.next
            if not newHead:
                newHead = prev
        
        while list2:
            curr = ListNode(list2.val)
            prev.next = curr
            prev = prev.next
            list2 = list2.next
            if not newHead:
                newHead = prev
        return newHead
