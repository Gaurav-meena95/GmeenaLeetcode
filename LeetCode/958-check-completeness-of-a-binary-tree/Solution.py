# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        def countnode(root):
            if not root:
                return 0
            return 1 + countnode(root.left) + countnode(root.right)
        count = countnode(root)
        def fn(root,i):
            if not root:
                return True
            if i > count:
                return False
            return fn(root.left, 2 * i) and fn(root.right, 2 * i + 1)
        return fn(root,1)