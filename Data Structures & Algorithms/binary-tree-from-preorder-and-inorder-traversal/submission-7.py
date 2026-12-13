# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        myDict = {}
        for i, num in enumerate(inorder):
            myDict[num] = i
        self.preIdx = 0
        def dfs(l, r):
            if self.preIdx >= len(preorder):
                return None
            if l > r:
                return None
            root = TreeNode(preorder[self.preIdx])
            index = myDict[root.val]

            self.preIdx += 1
            root.left = dfs(l, index - 1)

            root.right = dfs(index + 1, r)
            return root
        return dfs(0, len(inorder) - 1)
        

        