# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        self.l=[]
        
        def traverse(root):
            if root is None:
                return
            
            traverse(root.left)
            self.l.append(root.val)
            traverse(root.right)
        
        traverse(root)
        
        return self.l