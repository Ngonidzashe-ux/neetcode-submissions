"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []



Understand:
Input: A starting node
Output: A deep copy of the starting node
Edge case: Empty graph/None Starting Node
Constraints. It is connected, therefore can reach any node from the starting node

Match:
This is a graph traversal problem, where I have to visit every node in any way.
BFS/DFS works because with a connected graph, I can use either of them to visit every node
I will use dfs

Plan:
Create a helper function dfs(node) that will create a deep copy of the current node and return the node
oldToNew = {}
dfs(node):
    if the node is empty, return None
    if the node has been created, return the created Node

    cur = Node(node.val)
    oldToNew[Node] = cur
    for each neighbour in node.neighbrous:
        copy = dfs(neighbour)
        if copy:
            cur.neighbours.append(copy)
    return cur


"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}
        def dfs(node):
            if not node:
                return None
            if node in oldToNew:
                return oldToNew[node]
            
            cur = Node(node.val)
            oldToNew[node] = cur
            for nei in node.neighbors:
                copy = dfs(nei)
                if copy:
                    cur.neighbors.append(copy)
            return cur

        return dfs(node)


        