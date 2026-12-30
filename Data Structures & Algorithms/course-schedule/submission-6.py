"""
Understand:
Determine if we can finish all the courses. I think this means two things, return True if there is no cycle else false. If there is no cycle, we are guaranteed that we can complete all the courses.
Inputs: num of courses and prerequisites
Output: True or false
Edge cases: 0 courses

Match:
    This question can be modelled as a directed graph. Each course is a node and a prerequisite relationship [a, b] means a directed edge from a to b which means b is a neighbour of a.
    We can run dfs where we keep track of the parent or course we are looking for prerequisits for and if we find the current course, then return false because thats a cycle

Let dfs(course, parent) visit every course reachable from course and return true when done or return false if there is a cycle
Plan:

    dfs(course, parent):
        if course == parent:
            return False
        if course in visited:
            return True
        if course not in dict:
            return True
        for nei in dict[course]:
            if not dfs(nei, course):
                return False
        visit.add(course)
        return True

    Create an adj list.
    For each pair [a, b] in the prerequisites:
        add b into a's adj list

    visited = set()
    for course in range(numCourses):
        if not dfs(course, numCourses)):
            return False
    return True

"""


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not numCourses:
            return True

        def dfs(course):
            if course in visited:
                return True
            if course not in adjList:
                return True
            if course in visiting:
                return False
            visiting.add(course)
            for nei in adjList[course]:
                if not dfs(nei):
                    return False
            visiting.remove(course)
            visited.add(course)
            return True

        adjList = defaultdict(list)
        for a, b in prerequisites:
            adjList[a].append(b)

        visited = set()
        visiting = set()
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
        

        