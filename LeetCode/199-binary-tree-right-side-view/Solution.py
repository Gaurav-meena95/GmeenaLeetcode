# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        arr = []
        def fn(root,lvl):
            if not root:
                return 
            if len(arr) == lvl:
                arr.append([])
            arr[lvl].append(root.val)
            fn(root.left,lvl + 1)
            fn(root.right,lvl + 1)
        fn(root,0)
        ans = []
        for i in arr:
            ans.append(i[-1])
        return ans