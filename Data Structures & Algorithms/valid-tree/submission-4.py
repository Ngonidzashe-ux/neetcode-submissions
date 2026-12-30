"Has to be connected and without cycles"

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        for a, b in edges:
            adjList[a].append(b)
            adjList[b].append(a)
        

        visited = set()
        visiting = set()
        def dfs(node, parent):
            if node in visited:
                return True
            if node in visiting:
                return False
            visiting.add(node)
            for nei in adjList[node]:
                if nei != parent and not dfs(nei, node):
                    return False
            visiting.remove(node)
            visited.add(node)
            return True

        if dfs(0, n) and len(visited) == n:
            return True
        print(visited)

        return False
        