# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def validate(root,lower,upper):
            if root is None:
                return True
            if lower is not None and root.val<=lower:
                return False
            if upper is not None and root.val>=upper:
                return False
            return validate(root.left,lower,root.val) and validate(root.right,root.val,upper)
        return validate(root,None,None)
        