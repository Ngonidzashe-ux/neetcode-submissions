# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
ancestor = float(-inf)
stack = []

for each node:
    r



"""
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        stack = []
        stack.append((root, float("-inf")))
        res = 0
        while stack:
            node, maxAncestor = stack.pop()
            if node.val >= maxAncestor:
                res += 1
            if node.right:
                stack.append((node.right, max(maxAncestor, node.val)))
            if node.left:
                stack.append((node.left, max(maxAncestor, node.val)))
        return res


        