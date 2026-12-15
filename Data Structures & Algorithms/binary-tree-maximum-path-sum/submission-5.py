# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
I think left to right is always the longest path.
For each node, calculate the max path in the left subtree and right subtres
Then determine if including it self helps or not

or lets do inorder traversal for each node 

"""
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = float("-inf")

        def dfs(root):
            if not root:
                return 0
            leftSum = max(dfs(root.left), 0)
            rightSum = max(dfs(root.right), 0)
            self.res = max(self.res, leftSum + rightSum + root.val)
            return root.val + max(leftSum, rightSum)
        dfs(root)
        return self.res
        

        