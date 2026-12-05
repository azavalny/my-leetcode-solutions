# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        """
        return length of longest path(# edges) between two any nodes
        path may or may not pass through root

        dfs(node.left) and dfs(node.right) to find longest path from root to leaf and then add them to get global best
        diameter

        """
        diameter = 0

        def dfs(node):
            nonlocal diameter
            if node == None:
                return 0
            left_half = dfs(node.left)
            right_half = dfs(node.right)

            diameter = max(diameter, left_half + right_half)
            return 1 + max(left_half, right_half)
        dfs(root)
        return diameter