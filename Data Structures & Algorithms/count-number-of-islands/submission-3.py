"""
UMPIRE Approach:

We want to count the number of islands(connected 1s) in the whole grid.
Pseudocode:
For each element in the grid:
    if the element is a 1 and has not been visited:
        visit the element
        find all the ones that you can reach from that 1 and mark them visited as well
        Once done, increment a global res variable
return res

Since its graph traversal, we can use dfs
Let dfs(r, c) = Find all the connected 1s from it



"""



class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        res = 0
        visited = set()

        def dfs(r, c):
            if not (0 <= r < ROWS and 0 <= c < COLS) or (r, c) in visited or grid[r][c] == "0":
                return
            visited.add((r, c))
            for dr, dc in directions:
                dfs(r+dr, c+dc)
            return 
            
        for r in range(ROWS):
            for c in range(COLS):
                char = grid[r][c]
                if char == "1" and (r, c) not in visited:
                    dfs(r, c)
                    res+=1
        return res

        

        