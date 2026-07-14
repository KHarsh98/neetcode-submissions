# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None:
            return True

        if root is None:
            return False
        
        stack = [root]

        while(stack):
            node = stack.pop()
            if node.left: stack.append(node.left)
            if node.right: stack.append(node.right)

            if node.val == subRoot.val:
                # start a new dfs and compare both trees at the same time
                pairs = [(node, subRoot)]
                ok = True

                # Run both stacks at the same time 
                while pairs:
                    a, b = pairs.pop()
                    
                    if a is None and b is None:
                        continue # means passed without mismatch - both are none

                    if a is None or b is None:
                        ok = False # means one of them is None and other is not - mismatch
                        break

                    if a.val != b.val:
                        ok = False # value mismatch
                        break

                    pairs.append((a.left, b.left))
                    pairs.append((a.right, b.right))

                if ok:
                    return True

        return False
                