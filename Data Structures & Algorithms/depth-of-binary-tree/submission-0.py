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
        count = 1
        tempcount1 = 0
        tempcount2 = 0
        if not root.right and not root.left:
            return count
        if root.right:
            tempcount1 = self.maxDepth(root.right)
            tempcount1 += count
        if root.left:

            tempcount2 = self.maxDepth(root.left)
            tempcount2 += count
        return max(tempcount1, tempcount2) 
        
