''' Binary Tree node Structure 
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''

class Solution:
    def countLeaves(self, root):
        def fn(root):
            if not root:
                return 0
            if not root.left and not root.right:
                return 1
            return fn(root.left) + fn(root.right)
        return fn(root)
       