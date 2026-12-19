# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        idx = [0]
        def fn(idx,s,e):
            if s > e:
                return 
            rootval = preorder[idx[0]]
            mid = s
            for j in range(s,e+1):
                if rootval == inorder[j]:
                    mid = j
                    break
            idx[0] += 1
            root = TreeNode(rootval)
            root.left = fn(idx,s,mid-1)
            root.right = fn(idx,mid + 1,e)
            return root
        return fn(idx,0,len(preorder)-1)