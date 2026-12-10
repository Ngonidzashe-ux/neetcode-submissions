# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""
Understand

queue = [cur]
while queue:
    take the length of the queue
    create a level list
    for each elemetn in queue.
    pop it, add its children in queue and ad 

"""
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []

        q = deque()
        q.append(root)
        while q:
            level = []
            length = len(q)
            for _ in range(length):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            result.append(level)
        return result

        
        