# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def is_balanced(root):
            if root is None:
                return True,0
            else:
                balanced_l,height_l=is_balanced(root.left)
                balanced_r,height_r=is_balanced(root.right)
                balanced=balanced_l and balanced_r and abs(height_l-height_r)<=1
                height=1+max(height_l,height_r)
                return balanced,height
        balanced,height=is_balanced(root)
        return balanced