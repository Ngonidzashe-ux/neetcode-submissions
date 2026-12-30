class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        if not numCourses:
            return []
        
        res = []

        def dfs(course):
            if course in visited:
                return True
            if course in visiting:
                return False
            visiting.add(course)
            for nei in adjList[course]:
                if not dfs(nei):
                    return False
            visiting.remove(course)
            visited.add(course)
            res.append(course)
            return True

        adjList = defaultdict(list)
        for a, b in prerequisites:
            adjList[a].append(b)

        visited = set()
        visiting = set()
        for course in range(numCourses):
            if not dfs(course):
                return []
        return res
        