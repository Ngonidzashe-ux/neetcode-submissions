# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        q = deque()
        res = []
        q.append(root)
        while q:
            node = q.popleft()
            if node.val != float("inf"):
                res.append(str(node.val))
                if node.left:
                    q.append(node.left)
                else:
                    q.append(TreeNode(float("inf")))
                if node.right:
                    q.append(node.right)
                else:
                    q.append(TreeNode(float("inf")))
            else:
                res.append("N")


        return ",".join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        res = data.split(",")
        q = deque()
        root = TreeNode(int(res[0]))
        idx = 0
        q.append(root)
        while q:
            node = q.popleft()
            #left child
            idx += 1
            if idx < len(res) and res[idx] != "N":
                leftNode = TreeNode(int(res[idx]))
                node.left = leftNode
                q.append(leftNode)
            idx+=1
            if idx < len(res) and res[idx] != "N":
                rightNode = TreeNode(int(res[idx]))
                node.right = rightNode
                q.append(rightNode)

        return root
                
        
        

            
