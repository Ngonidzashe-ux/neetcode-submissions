# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [True, float("inf"), float("-inf")]
            
            leftTree, leftMin, leftMax = dfs(root.left)
            rightTree, rightMin, rightMax = dfs(root.right)
            if not (leftTree and rightTree):
                return [False, 0, 0]
            if root.right and root.val >= rightMin:
                return [False, 0, 0]
            if root.left and root.val <= leftMax:
                return [False, 0, 0]
            return [True, min(leftMin, rightMin, root.val), max(rightMax, leftMax, root.val)]
            
            
        return dfs(root)[0]