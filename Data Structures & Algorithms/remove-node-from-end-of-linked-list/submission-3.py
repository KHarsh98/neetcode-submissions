# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None

        c, length = head, 0

        while c:
            length+=1
            c = c.next
        c, prev = head, None
        for i in range(length):
            if i == (length-n):
                if prev:
                    prev.next = c.next
                else:
                    head = c.next
            prev = c
            c = c.next

        

        return head
