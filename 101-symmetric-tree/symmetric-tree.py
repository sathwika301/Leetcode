# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def mirror(a,b):
            if a is None and b is None:
                return True
            if a is None or b is None or a.val!=b.val:
                return False
            return mirror(a.left,b.right) and mirror(a.right,b.left)
        if root is None:
            return True
        return mirror(root.left,root.right)
        