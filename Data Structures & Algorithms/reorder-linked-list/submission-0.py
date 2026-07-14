# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        prev = slow.next = None
        
        # reversed
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp

        second = prev
        first = head

        while second:
            tf = first.next
            ts = second.next

            first.next = second
            second.next = tf

            first = tf
            second = ts

        

        

        
        


        


        