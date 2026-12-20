# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self._dfs(root) != -1

    def _dfs(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left = self._dfs(root.left)
        right = self._dfs(root.right)
        if not (-1 <= left - right <= 1) or left == -1 or right == -1:
            return -1
        return 1 + max(left, right)
        
