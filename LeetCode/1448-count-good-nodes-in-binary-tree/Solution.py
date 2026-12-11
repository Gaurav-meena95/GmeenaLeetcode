# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = [0]
        def fn(root,a):
            if not root:
                return -float('inf')
            if root.val >= a:
                ans[0] += 1
            x =  max(root.val , a)
            fn(root.left,x)
            fn(root.right,x)
        fn(root,root.val)
        return ans[0]