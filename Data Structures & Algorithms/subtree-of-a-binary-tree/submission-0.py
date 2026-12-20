# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if not root:
            return False
        if self.isTreeEqual(root, subRoot):
            return True
        
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        

    def isTreeEqual(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not q and not p:
            return True
        elif not q or not p:
            return False
        elif q.val != p.val:
            return False

        return self.isTreeEqual(p.left, q.left) and self.isTreeEqual(p.right, q.right)
        
