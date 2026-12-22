# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return True if self._dfs(root) != -1 else False
    def _dfs(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left_height = self._dfs(root.left)
        right_height = self._dfs(root.right)
        balance = abs(left_height - right_height)
        if left_height == -1 or right_height == -1:
            return -1
        if balance > 1:
            return -1
        return max(left_height, right_height) + 1
# left count, right count
# if count over 1
# then return height.
