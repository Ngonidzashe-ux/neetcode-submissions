# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#For each node, check if it is balanced or not. For each node, get the maxDepth of the left and right, if they are too different, then return false, then recursively call for right and left

#Let dfs = is the height of the subtree

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [True, 0]
            leftBalance, leftHeight = dfs(root.left)
            rightBalance, rightHeight = dfs(root.right)
            if not (leftBalance and rightBalance and abs(leftHeight - rightHeight) <= 1):
                return [False, leftHeight + rightHeight]
            return [True, 1 + max(leftHeight, rightHeight)]
        return dfs(root)[0]

    # def maxDepth(self, root):
    #     if not root:
    #         return 0
    #     left = self.maxDepth(root.left)
    #     right = self.maxDepth(root.right)
    #     return 1 + max(left, right)
    # def isBalanced(self, root: Optional[TreeNode]) -> bool:
    #     if not root:
    #         return True
    #     left = self.maxDepth(root.left)
    #     right = self.maxDepth(root.right)
    #     if abs(right - left) > 1:
    #         return False
    #     return self.isBalanced(root.left) and self.isBalanced(root.right)
        