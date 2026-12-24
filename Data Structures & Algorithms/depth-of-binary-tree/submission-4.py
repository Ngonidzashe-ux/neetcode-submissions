# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""
1. Approach: Bottom up because the children can give the parent their depths and the parent uses that
2. Traversal: Post Order because we deal with the children first and then the parent
3. Let dfs(...) = the depth of the binary tree that starts at the root
4. This means the state = root/node and return value = int/depth
5. Base case is when root is None, then depth is 0
6. When the children give me their depth, my depth is 1 + the max between them.


"""
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)
        return 1 + max(left, right)
        