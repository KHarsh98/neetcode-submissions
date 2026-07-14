"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return
        copymap = {}

        curr = head

        while curr:
            copy = Node(curr.val)
            copymap[curr] = copy
            curr = curr.next

        curr = head

        while curr:
            copy = copymap[curr]
            copy.next = copymap[curr.next] if curr.next else None
            copy.random = copymap[curr.random] if curr.random else None
            curr = curr.next

        return copymap[head]

        