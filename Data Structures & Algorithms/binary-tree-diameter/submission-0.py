# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
        self.diameter(root)
        return self.res

    def diameter(self,node):
        if node is None:
            return 0
        lh,rh=self.diameter(node.left),self.diameter(node.right)
        self.res = max(self.res,lh+rh)
        return 1+max(lh,rh)