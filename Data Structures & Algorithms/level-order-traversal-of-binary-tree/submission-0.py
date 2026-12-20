# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections
class Solution:
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        self.res = collections.defaultdict(list)
        self._dfs(root, 0)
        return list(self.res.values())

        
    def _dfs(self, root: Optional[TreeNode], height) -> None:
        if not root:
            return
        self.res[height].append(root.val)
        self._dfs(root.left, height + 1)
        self._dfs(root.right, height + 1)




    