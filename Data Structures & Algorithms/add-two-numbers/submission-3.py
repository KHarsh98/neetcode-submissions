# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        c1, c2, carry, last = l1, l2, 0, None
        
        while c1 and c2:
            print(f'{c1.val} {c2.val}')
            s = c1.val + c2.val + carry
            carry = s // 10
            c1.val = s % 10
            last = c1
            c1, c2 = c1.next, c2.next

        curr = c1 if c1 else c2 

        if curr:
            last.next = curr

            while curr:
                s = curr.val + carry
                carry = s // 10
                curr.val = s % 10
                last = curr
                curr = curr.next
        
        if carry > 0:
            last.next = ListNode(carry, None)
            
        return l1






        