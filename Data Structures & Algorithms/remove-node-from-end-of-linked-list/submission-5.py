# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        curr = head

        length = 0

        while curr:
            length+=1
            curr = curr.next

        nodeToRemove = length - n

        if length <= 1:
            return None

        prev, curr = None, head
        for i in range(nodeToRemove):
            prev = curr
            curr = curr.next
        if prev:    
            prev.next = curr.next
        else:
            head = curr.next

        return head