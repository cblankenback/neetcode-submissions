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

        left = self._dfs(root.left)
        right = self._dfs(root.right)
        total = abs(left - right)
        if left == -1 or right == -1:
            return -1
        elif total > 1:
            return -1
        

        return 1 + max(left, right)


# go to bottom branch
# send up height
# check if left height and right height are equal or off by one
# if they are off we can return -1 so the upper nodes know that lower is off bal
# if they are matching send up the remainder in balence could be 0 or 1 + current node
# then node checks for -1 or what the new balence is
