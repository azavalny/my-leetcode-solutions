# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        """
        balanced = depth of the two subtrees of every node never differs by more than one


        """
        is_balanced = True

        def dfs(node):
            nonlocal is_balanced
            if node == None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            if abs(left - right) > 1:
                is_balanced = False
            return 1 + max(left, right)
        dfs(root)
        return is_balanced