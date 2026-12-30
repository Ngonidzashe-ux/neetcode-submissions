

"""
Understand:
Return all cells where water can flow from that cell to both oceans by finding cells that are equal or lower in height in the traversal path

Return all cells where the water can flow from both oceans to reach them by traversing cells that are higher in height
Inputs: 2D Grid with int
Output = List of sublists containing the coordinates of the cell
Edge case: Empty Grid

Match:
This is similar to the island and treasures question in the need for us to change the perspective from which we are solving the problem to make it easier to tackle. However of course this is not a multi-source bfs

We can use either bfs or dfs for the traversal here because all we need to do is to find all reachable cells from the specific ocean in question and then we return all the cells that have been vistited by both oceanas

I opt to use dfs.
Let dfs(r, c, prevHeight) = visit all reachable cells from this cell i.e. all cells that have a higher height and have not beeen visited
Plan:
    if heights is empty:
        return []
    have visited sets for both atlantic and pacific oceans
    #Pacific

    For each element that is at the left most column or the first row:
        run dfs() and start with -inf as the prevHeight
    
    For each element that is at the right most column or last row:
        run dfs() and start with inf

    res = []
    for each element in both sets:
        add to the res 
    return res


    dfs(r, c, prevHeight):
        if the current cell is out of bounds or has been visted or its not higher than prevHeight"
        skip it

        visit this cell
        run dfs for all its neightbours
        return 



"""
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []
        def dfs(r, c, prevHeight, ocean):
            if (not (0 <= r < ROWS)
                or not (0 <= c < COLS)
                or heights[r][c] < prevHeight
                or (r, c) in ocean):
                return
            
            ocean.add((r, c))
            for dr, dc in directions:
                newr, newc = r + dr, c + dc
                dfs(newr, newc, heights[r][c], ocean)  
            return          

        ROWS = len(heights)
        COLS = len(heights[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        atl = set()
        pac = set()

        for r in range(ROWS):
            for c in range(COLS):
                if r == 0 or c == 0:
                    dfs(r, c, float("-inf"), pac)
                if r == ROWS - 1 or c == COLS - 1:
                    dfs(r, c, float("-inf"), atl)
        res = []
        for r, c in atl:
            if (r, c) in pac:
                res.append([r, c])
        return res



        