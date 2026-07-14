# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:        
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        self.best = 0

        def dfs(root):
            if not root:
                return 0
            # calculate the left height
            left = dfs(root.left)
            # calculate the right height
            right = dfs(root.right)

            # calculate the best diameter
            self.best = max(self.best, left + right)

            # return the height (not the diameter)
            return 1 + max(left, right)
        dfs(root)
        return self.best




        