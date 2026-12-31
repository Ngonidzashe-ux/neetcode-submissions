
"""
Start out with components = n
for node in range(n):
    parent[node] = node
    size[node] = 1
for each edge a, b:
    if union(a, b) which means there were not a single component:
        components -= 1
return components

def find(a):
    cur = a
    while cur != parent[cur]:
        cur = parent[cur]

    return cur
    
def union(a, b)
    rootA, rootB = find(a), find(b)
    if rootA == rootB:
        return False
    if size[rootA] < size[rootB]:
        parent[rootA] = rootB
        size[rootB] += size[rootA]
    else:
        parent[rootB] = rootA
        size[rootA] += size[rootB]
    return True



"""

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not n:
            return 0
        
        parent = [node for node in range(n)]
        size = [1] * n
        components = n

        def find(u):
            cur = u
            while cur != parent[cur]:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            return cur

        def union(u, v):
            rootU, rootV = find(u), find(v)
            if rootU == rootV:
                return False
            if size[rootU] <= size[rootV]:
                parent[rootU] = rootV
                size[rootV] += size[rootU]
            else:
                parent[rootV] = rootU
                size[rootU] += size[rootV]
            return True


        for u, v in edges:
            if union(u, v):
                components -= 1
        return components
        