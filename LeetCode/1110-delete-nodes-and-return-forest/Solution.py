# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def delNodes(self, root: Optional[TreeNode], to_delete: List[int]) -> List[TreeNode]:
        s = set(i for i in to_delete)
        ans = []
        def fn(root):
            if not root:
                return None
            root.left = fn(root.left)
            root.right = fn(root.right)
            if root.val  in s:
                if root.left:
                    ans.append(root.left)
                if root.right:
                    ans.append(root.right)
                return None
            return root

        remaining_root  = fn(root)
        if remaining_root:
            ans.append(remaining_root)
        return ans