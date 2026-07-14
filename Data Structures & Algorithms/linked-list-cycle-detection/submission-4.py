# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head.next or not head.next.next:
            return False

        slow, fast = head, head.next

        while fast and slow:
            try:

                if slow == fast:
                    return True

                slow = slow.next
                fast = fast.next.next
            except AttributeError: 
                return False

        return False
        