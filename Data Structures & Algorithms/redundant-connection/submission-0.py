"""
Understand: Return the edge such that if we connect it, we get a cycle

Match. This looks like it needs union find. First because of how we have to build the graph one edge a time and return the one that causes the edge. We dont return the first one we find, we continue trying to build because we need to return the last one in the input. Also why union find is because of the intuition, when given an edge, we can find out if they were already connected. If they were, then the new edge is adding a cycle. To find if they were connected can be done in Log N which is very good for our problme

Plan:
 for u, v in edges:
    if not union(u, v):
        res = [u, v]
return res


"""

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [node for node in range(len(edges) + 1)]
        size = [1] * (len(edges) + 1)
        
        def find(u):
            while u != parent[u]:
                # parent[u] = parent[parent[u]]
                u = parent[u]
            return u

        def union(u, v):
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            if size[ru] <= size[rv]:
                parent[ru] = rv
                size[rv] += size[ru]
            else:
                parent[rv] = ru
                size[ru] += size[rv]
            return True
        res = []
        for u, v in edges:
            if not union(u, v):
                res = [u, v]
        return res


        