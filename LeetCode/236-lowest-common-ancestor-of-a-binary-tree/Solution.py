# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def fn(root):
            if not root:
                return
            if root ==  p or root == q:
                return root
            leftN = fn(root.left)
            rightN = fn(root.right)
            if  leftN and  rightN:
                return root
            if leftN == None:
                return rightN
            else:
                return leftN
        return fn(root)