# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        if not root.left and not root.right:
            return 1
        max_left = 0
        max_right = 0
        if root.left:
            max_left = self.maxDepth(root.left)
        if root.right:
            max_right = self.maxDepth(root.right)
        
        return 1 + max(max_left, max_right)