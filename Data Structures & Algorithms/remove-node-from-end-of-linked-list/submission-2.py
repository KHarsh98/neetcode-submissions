# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        values = []

        c = head

        while c:
            values.append(c)
            c = c.next
        print(len(values))
        r = values[len(values)-n]
        c = head
        if c == r:
            head = r.next
            return head
        while c and c.next != r:
            c = c.next

        c.next = r.next

        return head
