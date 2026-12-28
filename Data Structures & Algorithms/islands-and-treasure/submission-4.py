"""
Understand:
Input = 2D grid with 0, -1 and 2147483647
Output = 2D grid with above numbers and distances to the treasure chest for the cells that can reach
Constraints: Cant traverse a water cell, modify the grid in place
Edge cases: Empty grid, gird with only 0 or only -1 or only 21474834

Match:
This is a graph traversal problem that can only start on the landcell
Since we want the smallest distance to a treasure chest, I choose BFS because of how it progress in all directions at the same time. DFS is not ideal because it favours the deepest tresure chest first and using it means we would have to be okay with another potential update to a land cell once reaching a closer cell. However, BFS guarantees that the first treasure is the closest to us


Plan:
dist = 0
if grid is empty:
    return 

Initialise a q that tracks the next cell to be explored
Append all the landcells into the queue so that we start with them
while q:
    dist += 1
    r, c = q.popleft
    for each neighbour in all 4 directions:
        smallest = INF
        if the neighbrous is treasure:
            mark grid[r][c] to be dist
            break
        if the neighbrour is -1:
            this road is done
        if the neigbours is INF:
            we can traverse this
        if the neighbours is some other number:
            smallest = min(this number, smallest)
        
    if smallest != INF:
        update the grid
    
There is something wrong here:
For cases where i reach water, it means i cant pass through it. Not sure how i can deal with this. I could not append it to the q for consideration. But then for those sides I append, how do I know which  land cell they will fulfill if we find a treasure along their path. 

This is a problem, so I will try to start from the treasures and expand from them and keeep the dist so far, and any reachable land cell from there is what i will use. Since I dont have time to change the pseudocode, I will go ahead and just code it up








"""



class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return

        INF = 2147483647
        q = deque()

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]
        ROWS = len(grid)
        COLS = len(grid[0])
        dist = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c))
        while q:
            dist += 1
            n = len(q)
            for i in range(n):
                r, c = q.popleft()
                for dr, dc in directions:
                    newr, newc = r+dr, c+dc
                    if not (0 <= newr < ROWS) or not (0 <= newc < COLS):
                        continue
                    if grid[newr][newc] == INF:
                        grid[newr][newc] = dist
                        q.append((newr, newc))
        return 
                

        