# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        n = len(preorder)
        idx = [0]
        def fn(idx,start,end):
            if start > end:
                return
            rootval = preorder[idx[0]]
            
            mid = start
            for j in range(start,end+1):
                if inorder[j] == rootval:
                    print(inorder[j])
                    mid = j
                    break
            idx[0] += 1
            root = TreeNode(rootval)
            root.left = fn(idx,start,mid -1)
            root.right = fn(idx,mid + 1, end)
            return root
        return fn(idx,0,n-1)