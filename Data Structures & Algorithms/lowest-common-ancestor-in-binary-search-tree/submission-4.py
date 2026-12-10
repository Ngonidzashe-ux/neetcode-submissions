# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""
Understand:
Return the lowest common ancestor for two nodes.
A node can be a descendant of itself as well so be aware

Plan:
Start at the root
if p.val <= q.val:
    left = p.val
    right = q.val
else:
    left = q.val
    right = p.val
if left <= root <= right:
    return root
else:
    if left <= root and root


"""
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root
        if p.val <= q.val:
            left = p.val
            right = q.val
        else:
            left = q.val
            right = p.val
        while cur:
            if left <= cur.val <= right:
                return cur
            elif left <= cur.val and right <= cur.val:
                cur = cur.left
            else:
                cur = cur.right
                
        