from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        q = deque([root])
        past = False
        while q:
            node = q.popleft()
            if not node:
                past = True
            else:
                if past:
                    return False
                q.append(node.left)
                q.append(node.right)
        return True