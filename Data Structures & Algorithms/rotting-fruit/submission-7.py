

"""
Understand:
Inputs: 2D grid with integers
Output: Minimum number of minutes till there is zero fruits
Edge case: No rotten fruits, no fresh fruits, empty grid

Match:
This is similar to Islands and treasures in that we we have to expand from a rotten fruit one level at a time until we reach all possible fresh fruits. Therefore I opt to use multi source bfs where i start from all the rotten fruits until we have none left. The graph could also be a disconnnected graph meaning we cant visit all the nodes therefore we need a way to handle that. 

Plan:
if the grid is empty:
    return 0

minute = 0
let numFresh = the number of fresh fruits
Let q = deque()
visited = set() since dont have to change the grid in place, we can just record a visit in the set
Append all the rotten fruits to the q:
While q is occupied:
    take the whole current level 
        r, c = pop from the queue
        if the element is fresh:
            rot it by decrementing numFresh
        add it to visited
        increment minute

    for each nei of the element:
        if it is valid position, it has not been visted and is fresh:
            add it to the q
if numFresh == 0:
    retrurn minutes
return -1




"""

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        visited = set()
        q = deque()

        numFresh = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    numFresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))
                    visited.add((r, c))
        
        minute = 0
        if q:
            minute = -1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if grid[r][c] == 1:
                    numFresh -= 1

                for dr, dc in directions:
                    newr, newc = r + dr, c + dc
                    if (not (0 <= newr < ROWS)
                        or not (0 <= newc < COLS)
                        or (newr, newc) in visited 
                        or grid[newr][newc] == 0
                        or grid[newr][newc] == 2):
                        continue
                    q.append((newr, newc))
                    visited.add((newr, newc))
            minute+=1
        if not numFresh:
            return minute
        return -1




        